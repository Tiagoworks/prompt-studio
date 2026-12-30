# Midjourney

Escolha Midjourney (**V9** padrão; `--niji 8` para anime) para direção de arte autoral, fotografia cinematográfica, atmosferas ricas e exploração criativa. Quando a peça exigir texto longo exato ou vetor editável, limite o texto a 1 a 4 palavras curtas ou direcione para Ideogram, GPT Image ou Recraft.

## Compressão do prompt

Comprima a base visual em sintagmas curtos e concretos separados por vírgula: sujeito nos primeiros tokens, ação, ambiente, luz, lente e estética, fechando com os parâmetros `--` no final separados por espaço e sem pontuação colada (teto de `4.096` caracteres na V9).

## Regras e parâmetros reais

- **Comprimento e naturalidade:** abra direto na cena sem comandos educados. Prompts curtos entregam fotos mais cruas; prompts detalhados aumentam o controle de composição e cenário.
- **`--raw` e `--s` (`--stylize`):** `--raw` desliga o polimento estético automático; `--s` varia de `0` a `1000` (padrão `100`). Combinar `--raw --s 50` (ou `--s 0`) entrega maior literalidade fotográfica do que `--s 0` sozinho.
- **Múltiplos `--sref`:** acompanhe `--sref` sempre de texto de prompt (URLs, códigos ou `--sref random`). Ao combinar 2 ou mais estilos, use pesos desiguais (`--sref URL1::2 URL2::1`) e ajuste `--sw` (`0` a `1000`, padrão `100`). Use `--sw`/`--sv` apenas com `--sref` (separados de Moodboards `--p`). Para transferir traço sem vazar paleta, converta a referência para escala de cinza antes do upload ou reduza `--sw` para `40` a `80`.
- **Edit Model (`--edit`):** aceita até **4 imagens de referência**, combina com `--sref` e herda o `--ar` da primeira imagem anexada (especifique `--ar` manualmente se quiser outro formato). Descreva apenas a alteração desejada e adicione `--raw` para preservar fidelidade facial (use `--edit` separado de `--tile` e Remix).
- **Flags ativos na V9:** use `--raw` (substitui o legado `--style raw`), `--draft` / `--sd` / `--hd` (substituem `--q`; HD limita AR a `4:1`), `--thinking`, `--exp`, `--tile` / `--tile x` / `--tile y`, `--ar`, `--no`, `--c`, `--w` e `--p`. Omita flags legados (`--oref`, `--ow`, `--cref`, `--upbeta`, `--turbo`, `--stop` e `::` na prosa).
- **Texto curto:** mantenha texto visível em 1 a 4 palavras entre aspas duplas, como `placa de neon "CAFÉ"`.

## Exemplo aplicado

```text
Retrato editorial de um chef picando salsinha fresca sobre tábua de madeira em cozinha de aço inox, vapor subindo de panelas ao fundo, luz lateral fria de janela em manhã chuvosa, lente 85 mm, profundidade de campo rasa, filme Kodak Portra 400 --ar 4:5 --raw --s 50
```

**Nota de uso:** os flags `--` acima substituem **Parâmetros externos**; acrescente parâmetros fora do bloco somente ao anexar imagens de referência ou abrir o Editor.

- **Consistência multi-sujeito (V9):** use `--edit` (até `4` imagens) com `--raw` nomeando cada sujeito; se houver vazamento de traços entre personagens, pré-componha os sujeitos em uma única imagem de entrada (veja `references/sub/estilos/consistencia-identidade-e-referencias.md`).
