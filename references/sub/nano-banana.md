# Google Nano Banana

Use **Nano Banana 3** (`gemini-nano-banana-3`, principal; variantes `gemini-nano-banana-2.1`, `gemini-3.1-flash-image` e `gemini-3-pro-image`) para geração, edição conversacional, fusão de referências, transparência alfa, camadas RGBA, máscara binária rígida e SVG editável.

## O que muda na prática

- **Referências:** aceita até **14 imagens** de entrada (até **4 rostos exatos** para consistência facial rígida e 6 a 10 objetos); recorte vistas individuais de *turnarounds* antes de reusar.
- **Upscaling direto (`task="upscale"`):** valide composição em `1K`/`2K` e amplie em um turno separado enviando apenas a imagem (omita texto e `aspect_ratio`). Para `8K`, parta de entrada `>= 2K`. Suporta proporções de `1:8` a `8:1` (`1:4`, `4:1`, `1:8`, `8:1`, `21:9`).
- **Camadas RGBA e transparência:** para decompor em **3 a 6 camadas PNG** (fundo opaco + objetos RGBA), mantenha `background: "auto"` (ou omita). Para sujeito isolado em PNG transparente, passe `background: "transparent"` em `PNG` e descreva `"sujeito isolado flutuando em canal alfa limpo, bordas nítidas"` (omitindo menção a fundo branco na prosa).
- **SVG em camadas (`task="svg_layering"`):** entrega `<text>` editável + grupos `<g>` + preview PNG em turno único. Cite fontes do **Google Fonts**, coloque cada texto literal entre aspas e considere `2K` como resolução das camadas raster embutidas.
- **Máscara binária rígida:** envie `base_image` opaca + `mask` em `PNG` sem perda com dimensões idênticas. **Polaridade oficial:** **branco (`> 127`) = EDITÁVEL**, **preto (`<= 127`) = PRESERVADO**.
- **Edição por 2 entradas (limpa + anotada):** envie a imagem limpa como `Imagem 1` (base preservada) e uma cópia com círculo ou seta vermelha saturada (3 a 6 px) como `Imagem 2` (guia espacial), descrevendo a saída limpa sem as marcações.
- **Infográficos e embalagens:** declare explicitamente cantos e áreas vazias para impedir tabelas ou créditos extras e revise datas, cifras e acentos PT-BR na saída.

## Exemplo aplicado

```text
Uma garrafa térmica cilíndrica de aço fosco em azul cobalto #1626C7, posicionada de frente e isolada em canal alfa totalmente transparente, com recorte nítido ao redor do cilindro. No terço médio da face frontal, o texto "SERRA 750ML" aparece uma única vez, centralizado em caixa alta branca #FFFFFF, fonte sem serifa condensada com acabamento serigrafado fosco. Dois difusores laterais de estúdio criam brilho suave nas bordas e revelam a pintura metálica levemente granulada.
```

**Parâmetros externos:** `gemini-nano-banana-3`, proporção `4:5`, resolução `2K` nativa, `background: "transparent"`, saída `PNG` (para ampliar a `4K` depois, faça um turno separado com `task="upscale"` omitindo texto e `aspect_ratio`).
