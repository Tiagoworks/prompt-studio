# Seedream (5.5 / 5.0)

- **Escopo e parâmetros do Seedream 5.5:** suporta **16 idiomas** (incluindo português), recomenda prompts de até **`600` palavras em inglês** (`300` chars em chinês), aceita até **10 referências**, entrega presets `1K`/`1.5K`/`2K` **ou** pixels exatos até `3840x2160` 4K (escolha um dos dois formatos), `background: "transparent"` em `PNG` para RGBA nativo e `layer_decomposition` (1 base + até 99 camadas, usado separado de `background`). Reserve geração em lote (`sequential_image_generation`) para o `Seedream 5.0 Lite`.
- **Marcação espacial inline:** escreva apontamentos espaciais diretamente dentro do texto do prompt em grade **`0-999` com `x` antes de `y`** (ordem inversa à de FLUX e Ideogram): `<point>x y</point>` e `<bbox>x1 y1 x2 y2</bbox>`.
- **Nitidez, texto denso e edições:** gere sempre em `>= 1K` (abaixo de `1024 px` suaviza microtextura), mantenha resolução/proporção nos controles externos (escrever `"4K"`/`"16:9"` no texto é ignorado) e, em edições, liste os invariantes preservados antes da mudança. Em cardápios e pôsteres acima de `300` caracteres, reduza a densidade textual e audite números e unidades.

Exemplo aplicado:

```text
Retrato de estúdio com lente 85 mm f/1.8 de uma mulher usando casaco de lã verde-oliva sobre gola alta creme, segurando um frasco de perfume de vidro âmbar próximo ao queixo. No rótulo branco do frasco, lê-se "SOLAR Nº 4" em tipografia serifada preta. Luz quente de difusor lateral à esquerda acende o vidro âmbar e projeta sombra suave no rosto, contra fundo de linho bege fora de foco.
```

**Parâmetros externos:** `Seedream 5.5`, proporção `4:5`, resolução `2K` (ou `3840x2160` em 16:9), `background: "opaque"` (ou `"transparent"` para recorte RGBA), `output_format: "png"`.

- **Consistência multi-referência:** cite explicitamente cada entrada por índice (`Image 1`, `Image 2` ou `@image1`) com função exclusiva e mantenha teto prático de `3` a `4` sujeitos simultâneos por cena (veja `references/sub/estilos/consistencia-identidade-e-referencias.md`).
