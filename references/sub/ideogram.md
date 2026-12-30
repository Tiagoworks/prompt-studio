# Ideogram (4.6 / 4.0 / 3)

## O que muda na prática

- **Magic Prompt e realismo:** recomende `Magic Prompt: OFF` em **Parâmetros externos** quando o prompt já estiver estruturado ou em JSON (use `ON`/`AUTO` só em ideias curtas). Em fotos reais, use `natural documentary photograph` e evite `"realistic"`/`"photorealistic"` no texto (empurra para render 3D); no 3.0, `Style: Realistic` bloqueia Style Presets/Refs.
- **JSON puro sem cercas Markdown:** entregue JSON puro na ordem oficial (`high_level_description`, `style_description` com `photo` **ou** `art_style`, e `compositional_deconstruction` com `background` + `elements` de tipo `"obj"`/`"text"` e `bbox` `[y_min, x_min, y_max, x_max]` em `0-1000`), com `color_palette` em HEX de 6 dígitos (até 16 globais e 5 por elemento). Liste os elementos críticos primeiro.
- **`Precise Edit` e `Layerize` no Ideogram 4.6 (polaridade invertida):** na máscara do `Precise Edit`, a polaridade é **oposta à do FLUX e do Nano Banana 3: preto = área a EDITAR e branco = área a PRESERVAR** (a máscara ocupa 1 dos 4 slots de referência; acima de 4K, use `context_window` para editar sem reduzir resolução). Para separar arte pronta em camadas com texto editável, use `Layerize` com `editable_text: true` e prompt curto de separação (ex.: `"Separe a bicicleta mantendo a sombra junto"`).
- **Texto, outpainting, referências e SVG (`ideogram-vector-1`):** coloque o texto principal no topo com acentos PT-BR exatos; para expandir bordas, prefira `Extend` sobre `Reframe`. No Ideogram 4.6, cite até `5` referências com `@img_1`..`@img_5` com papel único por slot. Em SVG (`ideogram-vector-1` / `Vectorizer`), passe `use_gradient: false` para cores chapadas (corte/serigrafia), lembrando que a saída vem em pilha plana (sem `<g>`), texto convertido em curvas e IDs de gradiente `g0` repetidos.

## Exemplos aplicados

Prosa natural:

```text
Pôster gráfico em papel creme texturizado (#F4EFE6). No topo, o título centralizado em duas linhas (linha 1: "FEIRA DE", linha 2: "DESIGN LOCAL") em fonte sem serifa geométrica grossa azul-marinho (#12263A), e logo abaixo o subtítulo espaçado "EDIÇÃO DE VERÃO" em terracota (#C85A32). No centro, ilustração em traço plano de uma cadeira de madeira de perfil, com um selo circular terracota no canto inferior direito contendo o texto creme "ENTRADA GRÁTIS". Na base, rodapé centralizado em letras pequenas azul-marinho com "14 E 15 DE NOVEMBRO • 10h ÀS 20h". Cantos superiores totalmente limpos e vazios em papel creme contínuo.
```

**Parâmetros externos:** `Magic Prompt: OFF`, estilo `Design`, proporção `2:3`, saída `PNG`.

Microexemplo JSON no schema oficial (cole apenas o objeto JSON):

```json
{
  "high_level_description": "Pôster gráfico editorial limpo sobre papel creme texturizado",
  "style_description": {
    "art_style": "Ilustração vetorial editorial plana minimalista com tipografia geométrica"
  },
  "color_palette": ["#F4EFE6", "#12263A", "#C85A32"],
  "compositional_deconstruction": {
    "background": "Papel creme texturizado contínuo #F4EFE6 com ampla margem livre",
    "elements": [
      {"type": "text", "content": "FEIRA DE\nDESIGN LOCAL", "bbox": [60, 120, 230, 880]},
      {"type": "text", "content": "EDIÇÃO DE VERÃO", "bbox": [250, 240, 310, 760]},
      {"type": "obj", "content": "Cadeira de madeira de perfil em traço plano azul-marinho #12263A", "bbox": [370, 260, 840, 740]}
    ]
  }
}
```
