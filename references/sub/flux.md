# FLUX (Black Forest Labs)

Escolha FLUX (**FLUX 3.1 Image** / FLUX 3 / FLUX.2) para fotorrealismo, luz física crível, texturas de materiais, controle repetível em JSON e texto integrado sobre superfícies reais como placas, rótulos e embalagens.

## O que muda na prática

- **Ordem por prioridade de tokens e fraseado positivo:** coloque o sujeito e a ação logo nos primeiros tokens, seguidos de estilo, cenário e detalhes secundários. Descreva positivamente o estado desejado (omita prompts negativos e pesos `(termo:1.3)`) e substitua pronomes vagos ("ele", "isso") pelo nome concreto do objeto em edições.
- **Calibração por versão:** no **FLUX.2 `[flex]`**, use `guidance` de `2.5` a `3.5` para textura natural, `4.5` como padrão equilibrado e `6.0` a `7.0` para tipografia rígida. No **FLUX 3 / 3.1**, omita `negative_prompt`, `seed`, `prompt_upsampling` e `guidance` (campos exclusivos de gerações anteriores). Em cenas cotidianas sem bokeh de estúdio, explicite abertura `f/8` a `f/16` e `matte skin finish, visible pores`.
- **Referências e resolução no FLUX 3.1:** aceita até **10 referências**; suba na ordem espacial esquerda para direita e nomeie papel, posição e luz de cada índice (`"image 1"`, `"image 2"`). Use `mode: "quality"` para tipografia e 4K (`resolution`: `auto`, `match_first_image`, `1k`/`2k`/`4k` ou `width`/`height` livres até `16,8 MP`, razão até `8:1`). No FLUX.2 Pro, mantenha o total combinado (referências + saída) dentro de `9 MP`.
- **Escolha do modo de edição no FLUX 3.1:** use **instrução pura** (com `resolution: "match_first_image"`) quando sombras, reflexos ou silhueta ultrapassam o recorte original; use **`bounding_boxes`** (`1` a `32` caixas `[y_min, x_min, y_max, x_max]` em `0-1`, omitindo `src_bbox` em objetos novos/substituições) para guiar posição deixando luz e sombra se adaptarem (dê 1 caixa por linha de texto citando o literal em `desc`); use **`mask` pintada** somente para trava pixel a pixel rígida (**preto `0` = travado em `images[0]`, branco `255` = editável**).
- **Texto integrado e cores HEX:** além do texto entre aspas duplas, descreva a superfície física (placa esmaltada, bordado, rótulo kraft) e pareie nome tonal + HEX vinculados ao substantivo (`"verde-petróleo escuro #1B6B6F"`). Prefira prosa para cenas livres ou JSON estruturado puro para produção repetível em lote.

## Exemplos aplicados

Prosa natural:

```text
Uma confeiteira de 35 anos polvilha açúcar de confeiteiro sobre um bolo de chocolate em uma bancada de mármore branco riscado, fotografada em câmera full-frame com lente 35 mm f/2.8. A confeiteira usa camisa de linho azul-petróleo #2E6F7E com mangas dobradas; em primeiro plano à direita há uma peneira de inox e farelos de cacau. Na parede de azulejos creme #F4EFE6 ao fundo, uma placa esmaltada gasta traz o texto "PADARIA DO PARQUE" em letras pretas sem serifa. Luz natural de fim de tarde entrando por uma janela lateral à esquerda, acendendo a nuvem de açúcar no ar em filme de grão fino.
```

**Parâmetros externos:** `FLUX 3.1 Image`, `mode: "quality"`, proporção `3:2`, `output_format: "png"` (em FLUX.2 `[flex]`, `guidance: 3.5`).

JSON estruturado para controle repetível:

```json
{
  "scene": "Bancada de mármore branco riscado em cozinha artesanal",
  "subject": "Frasco de vidro âmbar #9E5B24 com rótulo de papel kraft #C8A97E dizendo \"MEL SILVESTRE\" em tinta preta",
  "lighting": "Luz lateral de manhã entrando por janela à esquerda com sombras suaves",
  "camera": "Full-frame, lente 50 mm f/2.8, foco nítido no rótulo e fundo desfocado"
}
```
