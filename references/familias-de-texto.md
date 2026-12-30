# Famílias de Modelos de Texto

Consulte apenas a seção da família de destino.

## OpenAI (ChatGPT e API)

- **Papéis e cache:** coloque regras fixas e exemplos estáveis no topo (`Tools -> Developer -> Context`) e dados dinâmicos em `user` (na Responses API, posicione instruções reutilizáveis na primeira mensagem `developer` dentro de `input`). No chat sem API, use `## Instruções` e `## Dados` declarando o bloco de dados apenas como leitura.
- **Adesão literal:** escreva exceções legítimas na mesma frase da regra e delimite explicitamente o que o modelo executa sozinho vs. o que exige confirmação.
- **Parâmetros externos:** use `max_completion_tokens`, Structured Outputs (`strict: true`, todos os campos em `required`, opcionais com `null`) e controle profundidade/tamanho via `reasoning.effort` e `text.verbosity`.

## Anthropic (Claude)

- **XML quando separa blocos mistos:** use tags semânticas (`<documents>`, `<context>`, `<instructions>`, `<examples>`, `<output_format>`) no Nível 3 ou em contexto longo (posicionando `<documents>` no topo antes de `<instructions>`). Dispense XML em pedidos curtos de Nível 1.
- **Tom e escopo:** substitua caixa alta por prosa calma; em edição de texto ou código, restrinja a mudança exatamente ao trecho pedido. Peça início direto e parágrafos contínuos quando quiser prosa limpa.
- **Parâmetros externos:** a Anthropic mantém `max_tokens` (incluindo tokens de pensamento quando ativo). Em modelos com pensamento adaptativo, use `thinking: {type: "adaptive"}` com `output_config.effort` (`low` a `max`) em vez de `budget_tokens`. Use `output_config.format` para schema estruturado e `"Plain text only"` quando citações estiverem ativas.

## Google (Gemini)

- **Ordem e delimitador único:** em documentos longos ou múltiplos anexos, coloque todo o material no início e feche com regras e comando final. Use exclusivamente XML ou exclusivamente Markdown no mesmo prompt.
- **Multimodal e profundidade:** referencie cada mídia pelo papel (`MM:SS`, página/seção ou relação espacial); em OCR/visão, faça perguntas abertas com `[ILEGÍVEL]` para trechos borrados e extraia imagens semelhantes separadamente antes de comparar. Como responde de forma direta por padrão, peça explicitamente quando quiser explicação didática ou extensa.
- **Parâmetros externos:** use `system_instruction`, Context Caching, `responseSchema` para JSON rígido e Code Execution para cálculos exatos. Em modelos com controle de raciocínio, calibre via `thinking_level` (`MINIMAL` a `HIGH`/`XHIGH`), omitindo `thinking_budget`, `temperature`, `top_p` e `top_k`.

## Outras famílias de texto

- **Meta (Llama open-weight/local):** use escopo fechado, critérios claros de conclusão e divida tarefas compostas em etapas curtas (extrair, agrupar, concluir).
- **DeepSeek:** no modo de raciocínio, consolide instruções na mensagem `user` em zero-shot estrito (`temperature=1.0`, profundidade via `reasoning_effort`). No modo direto, aceita `system` e exemplos curtos.
- **Qwen:** quando a entrada misturar idiomas, explicite o idioma de saída e alinhe rótulos, chaves e exemplos ao mesmo idioma.
- **Mistral e modelos locais:** em modelos compactos/quantizados, use passos numerados afirmativos, divida tarefas longas em 2 prompts encadeados e use `format: "json"` ou JSON Schema nativo no Ollama/vLLM.
- **Grok:** em system prompts (especialmente tempo real/voz), use cabeçalhos `##` funcionais na ordem do fluxo (perspectiva operacional, objetivo, fluxo de conversa, limites e estilo), delimite busca web vs. texto fornecido e fixe registro formal quando quiser tom técnico.
