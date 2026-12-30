"""Regras deterministicas de lint para prompts de imagem (--mode image)."""

from __future__ import annotations

import json
import re
from typing import Any

INVISIBLE_SPACE_RE = re.compile(r"[\u00a0\u200b\ufeff]")
IMG_PT_SIGNAL_RE = re.compile(
    r"\b(?:foto|fotografia|ilumina[cç][aã]o|fundo|c[aâ]mera|lente|plano|sobre|sob|com|para|uma|retrato|"
    r"ao|da|do|das|dos|em|na|nas|nos|pelo|pela|um|luz|sombra|sombras|homem|mulher|cena|estilo|cor|cores|"
    r"branco|preto|azul|verde|suave|foco|parque|jardim|rua|mesa|parede|janela|est[uú]dio|"
    r"asfalto|cabelo|ombro|madeira|vidro|metal|papel|tecido|molhad[oa]|apoiad[oa]|escuro|claro)\b",
    re.IGNORECASE,
)
MJ_ANY_FLAG_RE = re.compile(
    r"(?<!\S)--(?:ar|no|sref|sw|sv|stylize|s|raw|tile|chaos|c|weird|w|p|v|niji|draft|sd|hd|thinking|edit|"
    r"exp|seed|iw|style|repeat|r|oref|ow|cref|q|quality|turbo|upbeta|stop)\b",
    re.IGNORECASE,
)
MJ_V9_DEAD_FLAG_RE = re.compile(
    r"(?<!\S)--(?:oref|ow|cref|q|quality|turbo|upbeta|stop)\b",
    re.IGNORECASE,
)
MJ_SREF_SEGMENT_RE = re.compile(r"--sref\s+(?:[^\s]+(?:\s+[^\s]+)*?)(?=\s--|$)", re.IGNORECASE)
MJ_MULTIPROMPT_RE = re.compile(r"(?<!https:)(?<!http:)::\s*-?\d*(?:\.\d+)?")
MJ_FLAG_PUNCT_RE = re.compile(r"(?<!\S)--(?!no\b|sref\b)[a-z]+\s+(?!https?://)[^\s,;]+[,;](?=\s|$)", re.IGNORECASE)
WEIGHT_PAREN_RE = re.compile(r"\([^()\n]{2,40}:\s*\d+(?:\.\d+)?\)")
FLUX_NEG_EN_RE = re.compile(r"(?<!\w)(?:no|without|don't|do\s+not|avoid|never)\s+[A-Za-zÀ-ÖØ-öø-ÿ]{2,}", re.IGNORECASE)
FLUX_NEG_PT_RE = re.compile(
    r"(?<!\w)(?:sem(?!\s+(?:serifa|brilho|emenda)\b)|evite|n[aã]o\s+(?:coloque|use|adicione|mostre|inclua|gere|deixe))\s+[A-Za-zÀ-ÖØ-öø-ÿ]{2,}",
    re.IGNORECASE,
)
IMG_BUZZWORD_RE = re.compile(
    r"\b(?:8k|16k|masterpiece|ultra[- ]?detailed|hyper[- ]?realistic|photorealistic|fotorrealista|"
    r"unretouched|flawless|piercing\s+eyes|pores\s+everywhere|award[- ]winning|trending\s+on\s+artstation|"
    r"hiper[- ]?realista|ultra[- ]?detalhad[oa]|obra[- ]?prima|tend[eê]ncia\s+no\s+artstation|qualidade\s+4k|"
    r"(?:IMG|DSC)_\d+\.(?:HEIC|JPG|JPEG|CR2))\b",
    re.IGNORECASE,
)
GROK_LORA_RE = re.compile(r"<lora:[^>]+>", re.IGNORECASE)
GROK_TRAP_RE = re.compile(r"\b(?:chromatic\s+fringing|crushed\s+shadows|slightly\s+underexposed)\b", re.IGNORECASE)
SHORT_HEX_RE = re.compile(
    r"(?<!number\s)(?<!no\.\s)(?<!decal\s)(?<!item\s)(?<![A-Za-z0-9#])#[0-9A-Fa-f]{3}\b(?![0-9A-Fa-f])",
    re.IGNORECASE,
)
FULL_HEX_RE = re.compile(r"#[0-9A-Fa-f]{6}\b")
TRANSPARENT_MENTION_RE = re.compile(r"\b(?:transparent|transparente|canal\s+alfa|alpha\s+channel)\b", re.IGNORECASE)
TRANSPARENT_CONFLICT_RE = re.compile(r"\b(?:checkerboard|white\s+background|fundo\s+branco|xadrez|quadriculado)\b", re.IGNORECASE)
IMG_LITERAL_META_RE = re.compile(
    r"(?:\b(?:linhas?-guia|guidelines?|300\s*dpi|300\s*ppi|plotter|keylines?|9-slice|sangria|gutter|mockup|"
    r"checkerboard|quadriculado|visible\s+grid|grade\s+\d+x\d+|\d+x\d+\s+grid)\b|\[FIG\s*\d+\])",
    re.IGNORECASE,
)
PT_PREP_RE = re.compile(
    r"^no\s+(?:centro|topo|fundo|meio|canto|lado|alto|ch[aã]o|papel|painel|quadro|primeiro|segundo|ter[cç]o|"
    r"rosto|olho|cabelo|ombro|pesco[cç]o|nariz|queixo|corpo|bra[cç]o|peito|pulso|dedo|bolso|colarinho|"
    r"cen[aá]rio|horizonte|c[eé]u|mar|rio|lago|ar|solo|asfalto|cimento|concreto|barro|cascalho|gramado|mato|"
    r"muro|teto|piso|telhado|port[aã]o|poste|corredor|quarto|banheiro|est[uú]dio|ambiente|balc[aã]o|fog[aã]o|"
    r"prato|copo|frasco|vidro|espelho|pote|vaso|r[oó]tulo|cartaz|p[oô]ster|livro|caderno|mapa|card|menu|bloco|"
    r"bot[aã]o|teclado|celular|monitor|carro|banco|sof[aá]|tapete|tecido|metal|a[cç]o|m[aá]rmore|gelo|fogo|"
    r"escuro|claro|sol|vento|foco|zoom|corte|enquadramento|parque|jardim|escrit[oó]rio|artstation|"
    r"mesmo|fim|final|in[ií]cio|ponto|estilo|modo|formato)\b",
    re.IGNORECASE,
)
FP_DEFECT_RE = re.compile(
    r"\b(?:remove|eliminate|strip|get\s+rid\s+of|remova|remover|elimine|tire)\s+"
    r"(?:[a-z\u00c0-\u00ff0-9,'-]+\s+){0,8}"
    r"(?:noise|blocks?|blocky|glare|fringing|mold|scratch(?:es)?|banding|speckles|artifacts?|blur|halos?|"
    r"grain|dust|creases?|stains?|compression|red[- ]eye|haze|watermarks?|chromatic\s+aberration|"
    r"ru[ií]do|blocos?|manchas?|reflexos?|riscos?|desfoque|mofo|gr[aã]o|poeira|dobras?|neblina|"
    r"marcas?\s+d['’]?[aá]gua|aberra[cç][aã]o\s+crom[aá]tica)\b",
    re.IGNORECASE,
)


def lint_image_prompt(
    text: str,
    engine: str,
    source: str,
    as_json: bool,
    strip_quotes_fn,
    estimate_tokens_fn,
) -> int:
    findings: list[dict[str, Any]] = []
    no_quotes = strip_quotes_fn(text)
    words = len(re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9]+(?:[-'][A-Za-zÀ-ÖØ-öø-ÿ0-9]+)*", text))
    chars = len(text.strip())

    if INVISIBLE_SPACE_RE.search(text):
        findings.append({
            "code": "INVISIBLE_SPACE",
            "severity": "WARN",
            "message": "Espaco invisivel (U+00A0/zero-width) detectado; normalize para espaco simples.",
        })

    if engine == "midjourney":
        dead_flags = MJ_V9_DEAD_FLAG_RE.findall(no_quotes)
        if dead_flags:
            findings.append({
                "code": "MJ_V9_DEPRECATED_FLAG",
                "severity": "FAIL",
                "message": "Flag removido ou incompativel na Midjourney V9 detectado (--oref/--ow/--cref/--q/--turbo/--upbeta/--stop).",
                "samples": dead_flags[:5],
            })
        without_sref = MJ_SREF_SEGMENT_RE.sub(" ", no_quotes)
        mp_hits = MJ_MULTIPROMPT_RE.findall(without_sref)
        if mp_hits:
            findings.append({
                "code": "MJ_V9_MULTIPROMPT_UNSUPPORTED",
                "severity": "FAIL",
                "message": "Sintaxe multi-prompt '::' na prosa e incompativel com Midjourney V7/V8/V9 (use apenas pesos em --sref).",
                "samples": mp_hits[:5],
            })
        if re.search(r"(?<!\S)--edit\b", no_quotes, re.IGNORECASE) and re.search(r"(?<!\S)--tile\b", no_quotes, re.IGNORECASE):
            findings.append({
                "code": "MJ_EDIT_TILE_CONFLICT",
                "severity": "FAIL",
                "message": "Midjourney --edit nao pode ser combinado com --tile.",
            })
        punct_hits = MJ_FLAG_PUNCT_RE.findall(no_quotes)
        if punct_hits:
            findings.append({
                "code": "MJ_FLAG_TRAILING_PUNCT",
                "severity": "FAIL",
                "message": "Pontuacao colada ao valor de flag Midjourney (ex.: '--ar 2:3,') invalida o parametro.",
                "samples": punct_hits[:5],
            })
        if re.search(r"(?<!\S)--style\s+raw\b", no_quotes, re.IGNORECASE):
            findings.append({
                "code": "MJ_LEGACY_STYLE_RAW",
                "severity": "WARN",
                "message": "Use '--raw' em vez da forma legada '--style raw' (padrao oficial atual da Midjourney V9).",
            })
        if re.search(r"(?<!\S)--sref\b", no_quotes, re.IGNORECASE):
            before_flags = re.split(r"(?<!\S)--[a-z]+\b", text.strip(), maxsplit=1, flags=re.IGNORECASE)[0]
            if not re.search(r"[A-Za-zÀ-ÖØ-öø-ÿ]{2,}", before_flags):
                findings.append({
                    "code": "MJ_SREF_NO_TEXT",
                    "severity": "FAIL",
                    "message": "Midjourney --sref exige sempre texto descritivo no prompt antes dos flags.",
                })
        if chars > 4096:
            findings.append({
                "code": "MJ_V9_OVER_CHAR_LIMIT",
                "severity": "WARN",
                "message": f"Prompt Midjourney V9 com {chars} caracteres (acima do teto de 4096 chars antes de reescrita).",
            })
    else:
        leaked_flags = MJ_ANY_FLAG_RE.findall(no_quotes)
        if leaked_flags:
            findings.append({
                "code": "MJ_FLAG_LEAK",
                "severity": "FAIL",
                "message": f"Flag estilo Midjourney detectado em prompt {engine}. Remova flags '--' da prosa e use parametros externos.",
                "samples": leaked_flags[:5],
            })

    if engine == "ideogram":
        weight_hits = WEIGHT_PAREN_RE.findall(no_quotes) + MJ_MULTIPROMPT_RE.findall(no_quotes)
        if weight_hits:
            findings.append({
                "code": "IDEOGRAM_WEIGHT_SYNTAX",
                "severity": "FAIL",
                "message": "Ideogram nao interpreta pesos '::' ou '(termo:1.3)' e os trata como palavras literais.",
                "samples": weight_hits[:5],
            })

    if engine == "flux":
        weight_hits = WEIGHT_PAREN_RE.findall(no_quotes)
        if weight_hits:
            findings.append({
                "code": "FLUX_WEIGHT_SYNTAX",
                "severity": "WARN",
                "message": "Sintaxe de peso '(termo:1.3)' nao e suportada pelo FLUX; descreva enfase visualmente na prosa.",
                "samples": weight_hits[:5],
            })

    if TRANSPARENT_MENTION_RE.search(no_quotes) and TRANSPARENT_CONFLICT_RE.search(no_quotes):
        findings.append({
            "code": "TRANSPARENT_BACKGROUND_CONFLICT",
            "severity": "FAIL",
            "message": "Conflito de transparencia: ao pedir fundo transparente, omita 'checkerboard', 'quadriculado' e 'white background' da prosa.",
        })

    if engine == "qwen" and estimate_tokens_fn(text) > 4500:
        findings.append({
            "code": "QWEN_OVER_TOKEN_LIMIT",
            "severity": "WARN",
            "message": f"Prompt Qwen-Image 3.0 estimado em {estimate_tokens_fn(text)} tokens (teto recomendado oficial: 4500 tokens).",
        })

    if engine == "recraft" and chars > 10000:
        findings.append({
            "code": "RECRAFT_OVER_CHAR_LIMIT",
            "severity": "FAIL",
            "message": f"Prompt Recraft V4/V4.1 com {chars} caracteres (teto oficial: 10000 chars).",
        })

    if engine == "grok":
        lora_hits = GROK_LORA_RE.findall(no_quotes)
        if lora_hits:
            findings.append({
                "code": "GROK_LORA_IGNORED",
                "severity": "WARN",
                "message": "Tags '<lora:...>' sao ignoradas no xAI Grok Imagine; descreva estilo e material em prosa.",
                "samples": lora_hits[:5],
            })
        trap_hits = GROK_TRAP_RE.findall(no_quotes)
        if trap_hits:
            findings.append({
                "code": "GROK_ARTIFACT_TRAP",
                "severity": "WARN",
                "message": "No Grok Imagine, termos como 'chromatic fringing'/'crushed shadows'/'slightly underexposed' geram artefatos ou cena escura demais.",
                "samples": trap_hits[:5],
            })

    if engine == "seedream" and words > 600:
        findings.append({
            "code": "SEEDREAM_OVER_WORD_LIMIT",
            "severity": "WARN",
            "message": f"Prompt Seedream 5.5 com {words} palavras (guia oficial recomenda ate 600 palavras em ingles).",
        })

    short_hex = SHORT_HEX_RE.findall(no_quotes)
    if short_hex:
        findings.append({
            "code": "SHORT_HEX_CODE",
            "severity": "WARN",
            "message": "Codigo HEX de 3 digitos detectado; use sempre #RRGGBB de 6 digitos pareado ao nome tonal.",
            "samples": short_hex[:5],
        })

    distinct_hex = {h.upper() for h in FULL_HEX_RE.findall(no_quotes)}
    if len(distinct_hex) > 4:
        findings.append({
            "code": "EXCESSIVE_HEX_CODES",
            "severity": "WARN",
            "message": f"{len(distinct_hex)} codigos HEX distintos em prosa (limite pratico: 2 a 3, ou ate 4 em mapas/pranchas tecnicas).",
            "samples": sorted(distinct_hex)[:6],
        })

    literal_meta = IMG_LITERAL_META_RE.findall(no_quotes)
    if literal_meta:
        findings.append({
            "code": "IMAGE_LITERAL_META_TERM",
            "severity": "WARN",
            "message": "Termo tecnico de layout/producao que tende a virar desenho literal; traduza para o efeito visual desejado.",
            "samples": literal_meta[:5],
        })

    no_mj_flags = re.sub(r"--no\s+.*?(?=\s--[a-zA-Z]|$)", "", no_quotes) if engine == "midjourney" else no_quotes
    is_pt = len(IMG_PT_SIGNAL_RE.findall(no_mj_flags)) >= 2
    neg_hits = [m.group(0) for m in FLUX_NEG_PT_RE.finditer(no_mj_flags)]
    for m in FLUX_NEG_EN_RE.finditer(no_mj_flags):
        phrase = m.group(0)
        if (is_pt and phrase.lower().startswith("no ")) or PT_PREP_RE.match(phrase):
            continue
        neg_hits.append(phrase)
    if neg_hits:
        findings.append({
            "code": "FLUX_FORBIDDEN_NEGATION" if engine == "flux" else "IMAGE_FORBIDDEN_NEGATION",
            "severity": "FAIL",
            "message": "Prompt de imagem exige estado visual 100% positivo; traduza negacoes ('sem/no/without/avoid/evite') para o estado final visivel desejado.",
            "samples": neg_hits[:5],
        })

    fp_hits = [m.group(0) for m in FP_DEFECT_RE.finditer(no_quotes)]
    if fp_hits:
        findings.append({
            "code": "IMAGE_FALSE_POSITIVE_DEFECT_LIST",
            "severity": "FAIL",
            "message": "Falso positivo detectado (lista de defeitos com 'remove/remova'); descreva positivamente o estado final limpo nos pixels.",
            "samples": fp_hits[:5],
        })

    buzz_hits = IMG_BUZZWORD_RE.findall(no_quotes)
    if buzz_hits:
        findings.append({
            "code": "EMPTY_QUALITY_BUZZWORD",
            "severity": "WARN",
            "message": "Chavao generico detectado (8k/masterpiece/hiper-realista). Substitua por sinais concretos de luz, lente e textura.",
            "samples": buzz_hits[:5],
        })

    fail_count = sum(1 for f in findings if f["severity"] == "FAIL")
    warn_count = sum(1 for f in findings if f["severity"] == "WARN")
    status = "FAIL" if fail_count > 0 else "PASS"
    payload = {
        "status": status,
        "mode": "image",
        "engine": engine,
        "source": source,
        "words": words,
        "chars": chars,
        "fail_count": fail_count,
        "warn_count": warn_count,
        "findings": findings,
    }
    if as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(f"prompt_lint (image/{engine}): {status} | palavras={words} | chars={chars} | fails={fail_count} | warns={warn_count}")
        for f in findings:
            sample = f" | ex: {', '.join(f['samples'])}" if f.get("samples") else ""
            print(f"  [{f['severity']}] {f['code']}: {f['message']}{sample}")
        if not findings:
            print("  Prompt de imagem limpo.")
    return 1 if status == "FAIL" else 0
