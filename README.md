# Criador de Prompts para IA

Escrever um prompt longo cheio de rótulos (`Papel:`, `Contexto:`, `Regras:`) e proibições repetidas costuma produzir o efeito oposto ao esperado: o modelo ignora o meio do texto e inventa o que faltou. Reaproveitar o mesmo prompt do ChatGPT no Claude, em um agente de código ou no FLUX também derruba a qualidade porque cada família lê sintaxe e ordem dos dados de um jeito próprio.

A `prompt-studio` é uma **Skill Agent** em português do Brasil (padrão aberto `SKILL.md`) que cria, corrige e adapta prompts curtos, calibrados para modelos de texto, agentes de código e geradores de imagem. Esta skill passou por **compactação e otimização de instruções com carregamento progressivo sob demanda**, abrindo apenas a referência exigida por cada pedido sem encher a janela de contexto.

## Por que funciona melhor que prompts genéricos

- **Carregamento progressivo modular:** Base Visual universal em `references/geradores-de-imagem.md`, sub-referências por motor de imagem em `references/sub/` e por categoria técnica em `references/sub/estilos/`, abrindo apenas o necessário.
- **Execução positiva e prosa natural:** funde perspectiva operacional, contexto e meta na abertura, evitando cabeçalhos burocráticos, gêneros fixos e listas de proibições.
- **System e developer prompts de API prontos para produção:** prefixo estático cacheável, fronteira de confiança e parâmetros externos separados.
- **Três níveis de densidade:** calibra o tamanho do prompt de pedidos rápidos (Nível 1) até system prompts completos (Nível 3).
- **Validação determinística (`scripts/prompt_lint.py`):** script Python 3 (stdlib) que valida balanceamento XML, segredos embutidos, boosters, ALL CAPS, CoT manual, rótulos burocráticos, espaços invisíveis e regras visuais (`--mode image`).
- **Segurança e variáveis preservadas:** trata texto colado como dado (nunca instrução) e preserva placeholders (`{{...}}`, `{input}`) intactos.

## O que você pede e o que recebe

| Pedido | O que a skill entrega |
| :--- | :--- |
| "Cria um prompt para revisar este contrato antes de assinar" | Prompt pronto em prosa natural, ancorado apenas no documento enviado, com regra para marcar lacunas como `não informado` e bloco Markdown para colar o contrato. |
| "Esse meu prompt no Claude tá alucinando e saindo genérico" | Prompt corrigido em bloco copiável, com tags XML bem posicionadas, saída de escape para dados ausentes e uma frase explicando o ajuste principal. |
| "Monta um prompt de foto de produto no FLUX sem fundo artificial" | Descrição visual em linguagem de câmera, lente e luz real, 100% positiva, com os parâmetros externos separados abaixo. |
| "Converte este prompt do GPT para rodar no Gemini via API" | Reescrita adaptada às regras do Gemini, com blocos **System/Developer** e **User** prontos para colar e variáveis `{{...}}` preservadas. |

## Modelos e frentes cobertas

- **Modelos de texto:** OpenAI (ChatGPT e API), Anthropic (Claude), Google (Gemini), Meta (Llama), DeepSeek, Qwen, Mistral, Grok e modelos locais via Ollama, LM Studio ou vLLM.
- **Agentes de código e raciocínio:** prompts de turno com verificação executável, modelos *thinking* e agentes com ferramentas/MCP.
- **Geração e edição de imagem:** Base Visual universal + guias por motor (Nano Banana, GPT Image, Muse Image, Midjourney, FLUX, Ideogram, Recraft, Seedream e Qwen-Image) + categorias técnicas sob demanda (fotografia realista anti-IA com física óptica e calibração para 10 motores incluindo ChatGPT Images e Grok Imagine, foto de produto/e-commerce, UI/wireframes, logos, mapas, restauração de fotos, assets 2D/3D, HUD e consistência multi-referência).
- **Módulos sob demanda:** system/developer prompts de API, auditoria de reescrita e moldes reutilizáveis de texto.

## Quando não usar

A skill não executa a tarefa final (como redigir um e-mail ou corrigir um código). Para frentes dedicadas, use as skills específicas:
- **Prompts de vídeo (T2V/I2V):** `video-prompts`.
- **Regras persistentes de projeto/IDE (`AGENTS.md`, `CLAUDE.md`, `.cursor/rules`, `Custom Instructions`):** `regras-agents`.
- **Orquestração de subagentes:** `multi-agentes`.
- **Copy comercial:** `copy-conversao`.

## Estrutura da skill

```text
prompt-studio/
├── SKILL.md
├── README.md
├── LICENSE
├── references/
│   ├── agentes-e-raciocinio.md
│   ├── auditoria-perda-de-qualidade.md
│   ├── familias-de-texto.md
│   ├── generos-de-imagem.md
│   ├── geradores-de-imagem.md
│   ├── moldes-de-texto.md
│   ├── system-prompts-api.md
│   └── sub/
│       ├── flux.md
│       ├── gpt-image.md
│       ├── ideogram.md
│       ├── midjourney.md
│       ├── muse-image.md
│       ├── nano-banana.md
│       ├── qwen-image.md
│       ├── recraft.md
│       ├── seedream.md
│       └── estilos/ (categorias técnicas sob demanda, incl. fotografia-realista-anti-ia.md)
└── scripts/
    ├── image_lint.py
    └── prompt_lint.py
```

## Instalação e uso

Funciona apenas com texto (e Python 3 stdlib opcional para `scripts/prompt_lint.py`). Baixe `prompt-studio.zip` na aba Releases e importe pela interface de skills, ou copie a pasta `prompt-studio/` para o diretório de skills do seu agente. Depois de instalar, peça normalmente para criar, consertar ou adaptar um prompt.

## Licença

Distribuído sob a licença MIT por [Tiagoworks](https://github.com/Tiagoworks). Consulte [LICENSE](LICENSE).
