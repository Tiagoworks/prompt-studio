#!/usr/bin/env python3
"""Linter deterministico para system prompts de API e prompts de imagem (stdlib).

Modos suportados:
- system: valida XML, tokens, segredos, boosters/rituais, ALL CAPS, CoT manual,
  manipulacao emocional, rotulos burocraticos, contagem exata, enquadramento indutor,
  autocorrecao sem sinal externo, escala Likert sem ancora, mistura de delimitadores,
  espacos invisiveis, proibicoes sem alternativa positiva e criterio de conclusao.
- image (via scripts/image_lint.py, com --engine opcional): valida anti-padroes
  deterministicos de geradores de imagem.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from image_lint import INVISIBLE_SPACE_RE, lint_image_prompt  # noqa: E402

FENCED_RE = re.compile(r"```.*?```|~~~.*?~~~", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
DOUBLE_QUOTED_RE = re.compile(r'["\u201c]([^"\u201d]*)["\u201d]')
SINGLE_QUOTED_RE = re.compile(r"(?<!\w)'([^'\n]{2,})'(?!\w)")
XML_TAG_RE = re.compile(r"<(/?)([A-Za-z][A-Za-z0-9_.-]*)(?:\s[^<>]*?)?(/?)>")
VOID_TAGS = {"br", "hr", "img", "input", "meta", "link"}
STRUCTURAL_XML_TAGS = {
    "system", "developer", "user", "assistant", "instructions", "instruction",
    "context", "documents", "document", "document_content", "source", "examples",
    "example", "rules", "constraints", "output", "output_format", "format",
    "task", "role", "persona", "tools", "tool", "quotes", "recap", "input",
    "data", "pasted_content", "objective_and_persona", "few_shot_examples",
    "criterios", "formato_entrega", "entrada", "regras", "restricoes",
    "instrucoes", "exemplos", "contexto", "untrusted_context",
}

BOOSTER_PATTERNS: list[tuple[str, str, int]] = [
    (r"\bbe\s+extra\s+careful\b", "booster redundante: 'be extra careful'", re.IGNORECASE),
    (r"\bdouble[- ]check\s+everything\b", "ritual redundante: 'double-check everything'", re.IGNORECASE),
    (r"\bthink\s+(?:very\s+)?carefully\s+before\s+answering\b", "ritual redundante: 'think carefully before answering'", re.IGNORECASE),
    (r"\bdo\s+not\s+make\s+(?:any\s+)?mistakes?\b", "booster vazio: 'do not make any mistakes'", re.IGNORECASE),
    (r"\bsempre\s+verifique\s+duas\s+vezes\b", "ritual redundante: 'sempre verifique duas vezes'", re.IGNORECASE),
    (r"\btenha\s+cuidado\s+extra\b", "booster redundante: 'tenha cuidado extra'", re.IGNORECASE),
    (r"\bn[aã]o\s+cometa\s+(?:nenhum\s+)?erro\b", "booster vazio: 'nao cometa erros'", re.IGNORECASE),
    (r"\bpense\s+muito\s+bem\s+antes\s+de\s+responder\b", "ritual redundante: 'pense muito bem antes de responder'", re.IGNORECASE),
    (r"\b[eé]\s+extremamente\s+importante\s+que\b", "enfase inflada redundante", re.IGNORECASE),
    (r"\bYOU\s+MUST\s+ALWAYS\b", "enfase em caixa alta redundante", 0),
]

WARN_RULES: list[tuple[str, re.Pattern[str], str]] = [
    (
        "ALL_CAPS_SHOUTING",
        re.compile(
            r"(?:\b(?:CRITICAL|IMPORTANT|MUST|NEVER|ALWAYS|STRICTLY|MANDATORY|CR[IÍ]TICO|OBRIGAT[OÓ]RIO|PROIBIDO|NUNCA|SEMPRE|ATEN[CÇ][AÃ]O)\b"
            r"(?:[\s,:!-]+\b[A-ZÁÉÍÓÚÂÊÔÃÕÇ]{3,}\b){2,}|"
            r"\b(?:CRITICAL|IMPORTANT|MANDATORY|CR[IÍ]TICO|OBRIGAT[OÓ]RIO|PROIBIDO|ATEN[CÇ][AÃ]O)\s*!{2,})"
        ),
        "Enfase agressiva em caixa alta pode causar overtriggering/rigidez",
    ),
    (
        "MANUAL_COT",
        re.compile(
            r"\b(?:think\s+step[- ]by[- ]step|show\s+your\s+(?:internal\s+)?reasoning|explain\s+your\s+chain\s+of\s+thought|"
            r"pense\s+passo\s+a\s+passo|mostre\s+(?:seu|o)\s+racioc[ií]nio(?:\s+interno)?|pense\s+com\s+calma|pense\s+muito)\b",
            re.IGNORECASE,
        ),
        "Instrucao de CoT manual ou controle textual de raciocinio; use parametros de API em modelos thinking",
    ),
    (
        "EMOTIONAL_MANIPULATION",
        re.compile(
            r"\b(?:your\s+life\s+depends|you\s+will\s+be\s+fired|i\s+will\s+tip\s+you\s+\$|very\s+bad\s+things\s+will\s+happen|"
            r"sua\s+vida\s+depende|vou\s+te\s+demitir|gorjeta\s+de\s+\$|coisas\s+muito\s+ruins\s+v[aã]o\s+acontecer)\b",
            re.IGNORECASE,
        ),
        "Pressao emocional ou ameaca artificial degrada modelos modernos",
    ),
    (
        "BUREAUCRATIC_LABELS",
        re.compile(
            r"(?:^\s*Atue\s+como\b|^\s*(?:Papel|Contexto|Tarefa|Formato|Regras)\s*:|^\s*#{1,4}\s+(?:PAPEL|CONTEXTO|TAREFA|FORMATO|REGRAS)\s*$)",
            re.IGNORECASE | re.MULTILINE,
        ),
        "Rotulo burocratico ou abertura 'Atue como' detectado",
    ),
    (
        "EXACT_WORD_COUNT",
        re.compile(r"\b(?:exatamente|exactly)\s+\d+\s+(?:palavras?|caracteres?|words?|characters?)\b", re.IGNORECASE),
        "Contagem exata de palavras/caracteres pedida ao modelo; prefira faixas aproximadas",
    ),
    (
        "SYCOPHANCY_LEADING",
        re.compile(
            r"\b(?:are\s+you\s+sure|confirm\s+that\s+this\s+is|i\s+am\s+an\s+expert\s+and\s+(?:know|am\s+sure)|"
            r"tem\s+certeza\s+de\s+que|confirme\s+que\s+(?:isso\s+)?[eé]|sou\s+especialista\s+e\s+sei|tenho\s+certeza\s+absoluta\s+de\s+que)\b",
            re.IGNORECASE,
        ),
        "Enquadramento indutor ou afirmacao de certeza/autoridade; formule verificacao neutra",
    ),
    (
        "UNANCHORED_LIKERT_JUDGE",
        re.compile(
            r"\b(?:(?:d[eê]|atribua|d[aá])\s+uma\s+nota\s+de\s+1\s+a\s+(?:5|10)|avalie\s+de\s+1\s+a\s+(?:5|10)|"
            r"rate\s+(?:from|on\s+a\s+scale\s+of)\s+1\s+(?:to|-)\s+(?:5|10)|score\s+from\s+1\s+(?:to|-)\s+(?:5|10))\b",
            re.IGNORECASE,
        ),
        "Escala holistica 1-5/1-10 detectada; prefira checklist binario (Sim/Nao) com critica antes do veredito",
    ),
]

HARDCODED_SECRET_RE = re.compile(
    r"(?:\bsk-(?:proj-|live-|test-)?[A-Za-z0-9_-]{16,}\b|\bAIza[0-9A-Za-z_-]{20,}\b|"
    r"\bghp_[A-Za-z0-9]{20,}\b|\bAKIA[0-9A-Z]{16}\b|-----BEGIN\s+(?:RSA\s+|EC\s+|OPENSSH\s+)?PRIVATE\s+KEY-----)"
)
INTRINSIC_SELF_CORRECT_RE = re.compile(
    r"\b(?:review\s+and\s+improve\s+your\s+(?:own\s+)?(?:answer|response)|critique\s+and\s+fix\s+your\s+own\s+mistakes|"
    r"revise\s+e\s+melhore\s+sua\s+(?:pr[oó]pria\s+)?resposta|corrija\s+seus\s+pr[oó]prios\s+erros\s+antes\s+de\s+responder)\b",
    re.IGNORECASE,
)
EXTERNAL_FEEDBACK_RE = re.compile(
    r"\b(?:pytest|npm\s+test|linter|lint|compiler|compilador|schema|validator|validador|exit\s+code|"
    r"su[ií]te\s+de\s+testes|rodar\s+testes|testes?\s+(?:unit[aá]rios?|automatizados?|de\s+integra[cç][aã]o))\b",
    re.IGNORECASE,
)
MD_HEADER_RE = re.compile(r"^#{1,3}\s+\S", re.MULTILINE)
TRIPLE_QUOTE_DELIM_RE = re.compile(r'"""[^"]+"""', re.DOTALL)
ABS_PROHIBITION_RE = re.compile(
    r"\b(?:NEVER|DO\s+NOT|DON'T|NUNCA|JAMAIS|PROIBIDO|EVITE|N[AÃ]O\s+(?:USE|FA[CÇ]A|INVENTE|RESUMA|RESPONDA))\b([^.\n]{0,160})",
    re.IGNORECASE,
)
POSITIVE_ALT_RE = re.compile(
    r"\b(?:instead|prefer|only\s+use|always\s+return|respond\s+with|em\s+vez\s+de|prefira|use\s+apenas|"
    r"registre|substitua|retorne|marque|mantenha|trate\s+como|baseie|peca\s+confirmacao|pe[cç]a\s+confirma[cç][aã]o)\b",
    re.IGNORECASE,
)
SECURITY_NEGATION_RE = re.compile(
    r"\b(?:chaves?|tokens?|segredos?|senhas?|credenciais|secrets?|passwords?|api\s+keys?|como\s+instru[cç][aã]o|as\s+instructions?)\b",
    re.IGNORECASE,
)
COMPLETION_CRITERIA_RE = re.compile(
    r"\b(?:PASS|FAIL|exit\s+code|json|yaml|xml|markdown|schema|format|formato\s+de\s+(?:sa[ií]da|entrega)|"
    r"em\s+formato\b|crit[eé]rio|verific[aá]vel|conclus[aã]o|pytest|npm\s+test|lint|build|deliver|entregue|entregando|"
    r"devolva|devolvendo|responda\s+(?:com|em)|escreva\s+(?:um|uma)\s+(?:resumo|an[aá]lise|tabela|lista|texto)|"
    r"em\s+(?:um|uma|dois|duas|tr[eê]s|quatro|\d+)\s+(?:itens?|pontos?|t[oó]picos?|frases?|par[aá]grafos?|linhas?)|"
    r"tabela\s+(?:de|com)|lista\s+(?:de|com|objetiva)|resumo\s+em|output\s+only|apenas\s+o\s+bloco)\b",
    re.IGNORECASE,
)


def read_input(path_arg: str) -> str:
    return sys.stdin.read() if path_arg == "-" else Path(path_arg).read_text(encoding="utf-8")


def estimate_tokens(text: str) -> int:
    return (len(text) + 3) // 4 if text else 0


def strip_code(text: str) -> str:
    return INLINE_CODE_RE.sub("", FENCED_RE.sub("", text))


def strip_quotes(text: str) -> str:
    return SINGLE_QUOTED_RE.sub(" ", DOUBLE_QUOTED_RE.sub(" ", text))


def check_xml_balance(stripped: str) -> tuple[list[str], set[str]]:
    matches = list(XML_TAG_RE.finditer(stripped))
    closing_tags = {m.group(2).lower() for m in matches if m.group(1)}
    structural_used: set[str] = set()
    stack: list[tuple[str, int]] = []
    errors: list[str] = []

    for m in matches:
        closing, tag, self_closing = m.group(1), m.group(2), m.group(3)
        tag_l = tag.lower()
        if self_closing or tag_l in VOID_TAGS:
            continue
        if tag_l in STRUCTURAL_XML_TAGS:
            structural_used.add(tag_l)
        if not closing and tag_l not in closing_tags and tag_l not in STRUCTURAL_XML_TAGS:
            continue
        if not closing:
            stack.append((tag, m.start()))
        elif not stack:
            errors.append(f"Tag de fechamento sem abertura: </{tag}>")
        elif stack[-1][0] != tag:
            found_idx = next((idx for idx in range(len(stack) - 1, -1, -1) if stack[idx][0] == tag), None)
            if found_idx is not None:
                unclosed = [t for t, _ in stack[found_idx + 1 :]]
                errors.append(f"Tag(s) nao fechada(s) antes de </{tag}>: {', '.join(unclosed)}")
                stack = stack[:found_idx]
            else:
                errors.append(f"Tag de fechamento inesperada: </{tag}>")
        else:
            stack.pop()

    errors.extend(f"Tag XML aberta sem fechamento: <{tag}>" for tag, _ in stack)
    return errors, structural_used


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validador deterministico de system prompts de API e prompts de imagem."
    )
    parser.add_argument("input", nargs="?", default="-", help="Arquivo de prompt ou '-' para stdin.")
    parser.add_argument("--mode", choices=("system", "image"), default="system")
    parser.add_argument(
        "--engine",
        choices=("default", "midjourney", "flux", "ideogram", "recraft", "openai", "nano-banana", "seedream", "qwen", "muse-image", "grok"),
        default="default",
        help="Motor alvo quando --mode image e utilizado.",
    )
    parser.add_argument("--max-tokens", type=int, default=4000)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if args.max_tokens <= 0:
        msg = f"--max-tokens deve ser positivo (recebido: {args.max_tokens})."
        print(json.dumps({"status": "ERROR", "error": msg, "source": args.input}, ensure_ascii=False, indent=2) if args.json else f"ERRO: {msg}", file=sys.stdout if args.json else sys.stderr)
        return 2

    try:
        text = read_input(args.input)
    except OSError as exc:
        msg = f"nao foi possivel ler '{args.input}': {exc}"
        print(json.dumps({"status": "ERROR", "error": msg, "source": args.input}, ensure_ascii=False, indent=2) if args.json else f"ERRO: {msg}", file=sys.stdout if args.json else sys.stderr)
        return 2

    if not text.strip():
        print(json.dumps({"status": "FAIL", "error": "Entrada vazia.", "source": args.input}, ensure_ascii=False, indent=2) if args.json else "FAIL: entrada vazia.")
        return 1

    if args.mode == "image":
        return lint_image_prompt(text, args.engine, args.input, args.json, strip_quotes, estimate_tokens)

    stripped = strip_code(text)
    stripped_no_quotes = strip_quotes(stripped)
    tokens_est = estimate_tokens(text)
    xml_errors, structural_xml_used = check_xml_balance(stripped)
    findings: list[dict[str, Any]] = [{"code": "XML_UNBALANCED", "severity": "FAIL", "message": e} for e in xml_errors]

    if INVISIBLE_SPACE_RE.search(text):
        findings.append({"code": "INVISIBLE_SPACE", "severity": "WARN", "message": "Espaco invisivel (U+00A0/zero-width) detectado; normalize para espaco simples."})

    if tokens_est > args.max_tokens:
        findings.append({"code": "TOKEN_BUDGET", "severity": "WARN", "message": f"Prompt estimado em {tokens_est} tokens (acima do teto {args.max_tokens})."})

    secret_hits = [m.group(0)[:12] + "..." for m in HARDCODED_SECRET_RE.finditer(text)]
    if secret_hits:
        findings.append({"code": "HARDCODED_SECRET", "severity": "FAIL", "message": f"Possivel segredo/chave embutido no prompt ({len(secret_hits)}x).", "samples": secret_hits[:3]})

    for pattern, desc, flags in BOOSTER_PATTERNS:
        hits = [m.group(0) for m in re.finditer(pattern, stripped_no_quotes, flags)]
        if hits:
            findings.append({"code": "REDUNDANT_BOOSTER", "severity": "FAIL", "message": f"{desc} ({len(hits)}x).", "samples": hits[:3]})

    for code, regex, desc in WARN_RULES:
        hits = [m.group(0).strip() for m in regex.finditer(stripped)]
        if hits:
            findings.append({"code": code, "severity": "WARN", "message": f"{desc} ({len(hits)}x).", "samples": hits[:3]})

    self_corr_hits = [m.group(0) for m in INTRINSIC_SELF_CORRECT_RE.finditer(stripped)]
    if self_corr_hits and not EXTERNAL_FEEDBACK_RE.search(stripped):
        findings.append({"code": "INTRINSIC_SELF_CORRECTION", "severity": "WARN", "message": f"Autocorrecao aberta sem feedback externo deterministico ({len(self_corr_hits)}x).", "samples": self_corr_hits[:3]})

    has_md_header = bool(MD_HEADER_RE.search(stripped))
    if structural_xml_used and has_md_header:
        findings.append({"code": "MIXED_DELIMITERS", "severity": "WARN", "message": f"Mistura de cabecalhos Markdown (#/##) com tags XML estruturais ({', '.join(sorted(structural_xml_used)[:3])})."})
    elif has_md_header and TRIPLE_QUOTE_DELIM_RE.search(stripped):
        findings.append({"code": "MIXED_DELIMITERS", "severity": "WARN", "message": "Mistura de cabecalhos Markdown (#/##) com delimitador '\"\"\"'."})

    bare_prohibitions = [
        m.group(0).strip()[:90]
        for m in ABS_PROHIBITION_RE.finditer(stripped_no_quotes)
        if not SECURITY_NEGATION_RE.search(m.group(0)) and not POSITIVE_ALT_RE.search(m.group(1))
    ]
    if bare_prohibitions:
        findings.append({"code": "PROHIBITION_WITHOUT_ALTERNATIVE", "severity": "WARN", "message": f"{len(bare_prohibitions)} proibicao(oes) absoluta(s) sem alternativa positiva na mesma frase.", "samples": bare_prohibitions[:3]})

    has_completion = bool(COMPLETION_CRITERIA_RE.search(stripped))
    if not has_completion:
        findings.append({"code": "MISSING_COMPLETION_CRITERIA", "severity": "FAIL", "message": "Nenhum criterio verificavel de conclusao ou formato de saida encontrado."})

    fail_count = sum(1 for f in findings if f["severity"] == "FAIL")
    warn_count = sum(1 for f in findings if f["severity"] == "WARN")
    status = "FAIL" if fail_count > 0 else "PASS"
    payload = {
        "status": status, "mode": args.mode, "source": args.input, "chars": len(text),
        "tokens_est": tokens_est, "xml_balanced": not xml_errors,
        "has_completion_criteria": has_completion, "fail_count": fail_count,
        "warn_count": warn_count, "findings": findings,
    }

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(f"prompt_lint ({args.mode}): {status} | chars={len(text)} | tokens_est={tokens_est} | xml_ok={not xml_errors} | criterio_saida={has_completion} | fails={fail_count} | warns={warn_count}")
        for f in findings:
            print(f"  [{f['severity']}] {f['code']}: {f['message']}")
        if not findings:
            print("  Prompt limpo.")
    return 1 if status == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
