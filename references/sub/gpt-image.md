# OpenAI GPT Image

Escolha OpenAI **GPT Image 2.6** (`gpt-image-2.6-sunburst` para detalhe/edição; `gpt-image-2.6-flare` para iteração rápida) ou **2.5** para infográficos, texto denso de alta fidelidade, diagramas, interfaces, ângulos de câmera literais e recortes PNG/WebP transparentes. Abra pela geometria de câmera e calibre `quality` e `complexity` separados.

## O que muda na prática

- **Comece pela câmera:** abra o prompt com enquadramento, ângulo e lente, como plano médio frontal no nível dos olhos com lente 50 mm. O modelo interpreta geometria de câmera ao pé da letra.
- **Restrições no rodapé (`Constraints:`) e trava de branco neutro:** diferente de difusão pura, o GPT Image 2.5/2.6 obedece restrições curtas em formato positivo no rodapé (`"Constraints: only the requested subject, clean pure background, crisp margins"`), mantendo fora termos de fundo xadrez (`checkerboard`, `quadriculado`). Para neutralizar o viés quente/amarelado em cenas reais, ancore `color temperature 6500K, daylight neutral white balance, crisp white highlights, cool neutral shadows` (ou `7000K` se ainda aquecer).
- **Calibração de `quality`, `complexity` e tamanhos:** `quality` aceita `auto`/`low`/`medium`/`high`/`xhigh`/`max`; `complexity` (`low`/`medium`/`high`, padrão `high`) controla o planejamento independente da renderização (use `high` para texto denso e `low`/`medium` em edições pontuais). Tamanhos customizados usam lados múltiplos de `16` (máx. `3840 px`, proporção `1:3` a `3:1`). Omita parâmetros legados (`response_format`, `style`, `input_fidelity`, `reasoning.summary`, `quality: "standard"|"hd"`).
- **Camada `markup` em edição:** use um PNG transparente sobreposto à primeira imagem com dimensões idênticas (em vez de `mask`). Quando regiões precisarem ficar idênticas em pixel, componha a edição sobre o original por máscara fora do modelo.
- **Fundo transparente, `svg` e `gif` (GPT Image 2.6):** combine sujeito isolado flutuando com bordas recortadas limpas e `background="transparent"` em `png` ou `webp` lossless. Em `output_format="svg"`, o motor gera XML estático (`n=1`, edição aceita apenas entrada raster). Em `output_format="gif"`, defina `frame_count` (`2` a `16`) e `frame_duration_ms` (`20` a `2000` ms) e descreva o retorno suave de loop no próprio prompt.

## Exemplos aplicados

Geração com câmera literal e luz neutra:

```text
Plano médio frontal na altura dos olhos com lente 50 mm de uma arquiteta analisando plantas impressas sobre uma mesa branca em um estúdio claro. Manhã de céu encoberto com luz natural difusa entrando por uma parede de vidro à direita, temperatura de cor 6500K com balanço de luz do dia neutro preservando o branco puro do papel e da parede. Foco nítido na arquiteta e nos desenhos, com estantes de maquetes suavemente desfocadas ao fundo.
```

**Parâmetros externos:** `gpt-image-2.6-sunburst`, `size="1024x1536"`, `quality="high"`, `complexity="medium"`, `output_format="png"`.

Edição preservando transparência:

```text
Mantenha a garrafa, a posição, o ângulo e a iluminação da imagem original e preserve integralmente o fundo transparente limpo ao redor da garrafa. A tampa agora é laranja fosco #E85D04.
```

**Parâmetros externos:** `background="transparent"`, `quality="high"`, `complexity="low"`, `output_format="png"`.

- **Consistência multi-referência:** aceita até `16` imagens no endpoint de edição; atribua 1 papel exclusivo por índice (`Image 1`, `Image 2`) e repita os invariantes em cada turno (veja `references/sub/estilos/consistencia-identidade-e-referencias.md`).
