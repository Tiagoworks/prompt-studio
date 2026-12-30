# Fotografia Realista Anti-IA (Física Óptica + Calibração por Modelo)

Combine com a Base Visual (`references/geradores-de-imagem.md`) e o guia do motor alvo (`references/sub/<modelo>.md`) para fotos indistinguíveis de câmera real ou celular, sem HDR chapado, pele plástica, luz de estúdio oculta ou cenário estéril. Sintaxe geral, `v0`, Slot 1 e API ficam na Base Visual e no guia do motor.

## 1. Fusão em 3 níveis (`Usuário > Padrão`)

- **Nível 1 (pedido curto):** sujeito 100% intacto + chassi físico de 5 peças: (1) postura calma cotidiana, (2) ambiente comum com leve bagunça vivida, (3) lente `26 mm` de celular com foco profundo, (4) 1 luz natural nomeada com queda e sombra de contato, (5) 2 pistas sutis de textura/rugosidade + ruído fino de luminância nas sombras.
- **Nível 2 (estilo/lente/ação/texto explícitos):** obedeça integralmente ao usuário e injete física óptica apenas nos slots abertos.
- **Nível 3 (edição I2I):** base no Slot 1, 1 mudança em estado final concreto, rótulo pequeno preservado literalmente (sem retranscrever) e cláusula de preservação no fim.

## 2. Gatilhos paradoxais (troca obrigatória)

| Evitar | Substituir por (estado físico positivo) |
| :--- | :--- |
| `photorealistic`, `8K`, `masterpiece`, `ultra detailed`, `flawless`, `raw`, `unretouched` | `foto direta de câmera comum` / `registro casual de celular`, leve estouro nas altas luzes, ruído fino de luminância nas sombras, contraste orgânico |
| EXIF/arquivo solto (`IMG_4821.HEIC`, `ISO 100`, `1/1000s`) | Efeito óptico visível: `leve estouro no céu claro`, `ruído fino nas sombras`, `leve desfoque de movimento na mão` |
| `Kodak Portra 400`, `85mm f/1.8` em foto crua | `cores naturais contidas sob balanço de luz do dia` + `lente 26 mm de celular com foco profundo` |
| `piercing eyes with detailed iris fibers` | `olhos relaxados com esclera levemente off-white, brilho úmido natural e reflexo discreto da luz da cena` |
| `pores everywhere`, `detailed skin defects` | 2 a 3 pistas em dupla escala (longe e zoom): leve variação de tom, rubor sutil nas narinas, poros finos na sombra lateral |
| `symmetrical portrait`, `staring intensely` | Enquadramento casual levemente fora do centro, leve assimetria natural, olhar tranquilo fora da lente |

## 3. Física óptica, luzes difíceis, biologia e ambiente vivido

- **Alcance dinâmico e óptica:** autorize estouro branco puro em janelas/céu claro, sombras fechadas nos cantos com ruído fino de luminância e decaimento `1/d²`. Âncoras: `24-26 mm` celular foco profundo (`~f/6.3` eq.); `24 mm tilt-shift` altura do peito (verticais retas); `35/50 mm` (queda gradual); `100 mm macro f/8` (vidro/cáusticas).
- **5 luzes difíceis (nomeie toda fonte ativa):** **mista** (atribua cada fonte à sua superfície); **sol duro de meio-dia** (sombras curtas, escuras e de bordas nítidas); **flash direto** (luz frontal dura, contorno de sombra nítido na parede atrás, pele levemente superexposta, fundo no escuro); **noite urbana real** (céu/janelas totalmente escuros + 1 fonte prática, ex.: `poste de vapor de sódio âmbar`); **contraluz real** (contorno nos cabelos/ombros, rosto na penumbra sob luz estritamente traseira).
- **Biologia:** pele clara com espalhamento subsuperficial quente nas bordas de sombra e rubor nas narinas; pele negra/parda escura com volume por reflexos especulares suaves na testa, maçãs e dorso nasal refletindo a cor da fonte e sombras profundas ricas. Fios soltos na luz, vincos articulares, pega com peso; pelo seco volumétrico seguindo ossos/músculos; pelo molhado em mechas triangulares com brilho localizado.
- **4 causas de ambiente vivido:** (1) gravidade (poeira só em planos horizontais voltados para cima); (2) contato/frestas (oclusão escura em rodapés e sob bases); (3) uso frequente (desgaste em maçanetas, interruptores, bordas); (4) rotina (objetos tortos, almofada afundada, copo pela metade, cabos conectados, microchanfros).
- **Paisagens:** `fundo -> plano médio -> primeiro plano`, perda atmosférica com a distância, leve estouro no céu e frase isolada para neblina/chuva/poças.

## 4. Calibração anti-IA por gerador (10 famílias)

| Motor | Vícios de IA | Contraprompt positivo + controles | Armadilhas |
| :--- | :--- | :--- | :--- |
| **ChatGPT / GPT Image** (2.6/2.5/1.5) | Viés amarelado/sépia, cara de banco de imagem, pele retocada, bokeh de estúdio, mesa estéril | Câmera primeiro; `color temperature 6500K` (ou `7000K`), `daylight neutral white balance, crisp white highlights, cool neutral shadows`; `unposed smartphone snapshot`; `real skin texture with visible pores, faint redness, subtle uneven tone`; detalhes vividos (`crumbs, crumpled napkins, stray hairs`); `Constraints:` positivo | `"white background"` (não tira amarelo); `"slightly burnt"` (use `"lightly browned"`); `"professional"`, `"golden hour"`, `"cinematic"`; prompts ~2.300 chars; ajuste de cor no chat (redesenha tudo) |
| **Nano Banana** (3/2.1/Pro/2) | HDR plano, microcontraste alto (NB3), pele cerosa, sombra dura amaciada, noite azulada, deriva em 3+ edições | Limites de câmera (estouro + ruído nas sombras); atmosfera/poças em frase isolada; sombras de borda nítida em sol forte; passe 2 NB3: `"reduza apenas o microcontraste e a nitidez de borda, suavize os brilhos e deixe a iluminação como foto comum de celular"` | Empilhar 4+ edições (volte à `v0` em 1 passe); `8K`/`masterpiece` |
| **Midjourney** (V9/V7/V6.1) | Estética editorial automática, pele cerosa, olhos borrados em corpo inteiro, brilho de filtro | `--raw` + `--s 50` (cru/produto) ou `--s 100-150` (retrato); `35mm lens, f/5.6`, `film grain`, `diffused overcast light`, `harsh flash, paparazzi, raw, direct`; `natural skin pores`, `small scar`, `caught mid-sentence`; `--no plastic skin, waxy skin, airbrushed` no fim | `"photorealistic"`, `"8K"`, `"perfect"`, `"award-winning"`, `"cinematic + moody + epic"`, `--s` alto com `--p`, prompt de 3 palavras sob `--raw` |
| **FLUX (BFL)** (3.1/2/Ultra/Kontext) | Pele plástica (`guidance >= 3.5`), bokeh automático, queixo partido (1 dev), deriva no Kontext | 100% positivo; `f/8-f/16` para foco profundo; `visible pores, natural skin texture, matte skin finish, diffused natural light`; `early digital camera, slight noise, flash photography, candid`; `guidance 2.5-3.5` (FLUX.2 `[flex]`) ou `"raw": true` (Ultra); preservação explícita em edições | `"no plastic skin"` (gera pele plástica), omitir abertura, `guidance` alto |
| **Meta Muse Image** (2.0/1.0) | HDR uniforme, falta de estouro/simplificação nas sombras, objetos sem peso, pose coreografada | **Exposição antes de textura** (`plano -> cena -> evidência física -> contexto -> acabamento`): `directional sun with cooler reflected light in the shadows; bright skin patches lose fine detail, deep clothing folds lose texture`; `feet press visibly into the ground`, `fingers grip with real weight`; fundo calmo; `@Image1..@Image10` | `"Make it realistic"`, EXIF solto, listas longas de poros/grão |
| **xAI Grok Imagine** (Aurora/2.0) | Pele brilhante/boneca, plastificação em ~3 edições, rosto de modelo, *texture bleed* | **Sujeito primeiro** (`Sujeito -> Detalhes -> Luz -> Cor -> Composição`, 4-6 frases); materiais concretos (`matte sage-green ceramic`, `brushed steel with fine horizontal grain`); `bright and warm with gentle shadows and textured highlights`; contagem exata; edições com 1-3 mudanças na frente e `< 3` passes | `chromatic fringing`, `dust`, `scratches` (sujeira literal); `"slightly underexposed"` / `"crushed shadows"`; repetir `"more realistic"`; `<lora:...>`; abrir edição com `"keep everything"` |
| **Ideogram** (4.6/4.0/3.0) | Pele polida, cena superproduzida e texto intrusivo com `Magic Prompt` ativo | `Magic Prompt: OFF`; `natural documentary photograph, natural skin texture, subtle pores`; no 3.0: `Style: Realistic` (bloqueia Presets/Refs) + `Negative prompt` (`plastic skin, excessive retouching, harsh glare`, removido no 4.0+) | `"realistic"` / `"photorealistic"` no texto (render 3D) |
| **Recraft** (V4.1/V4/V3) | Estética comercial/HDR em `realistic_image`, `hdr`, `studio_portrait`, `enterprise` | V3: `realistic_image/natural_light`, `hard_flash`, `retro_snapshot`, `motion_blur`, `evening_light` ou `style_id` com 3-5 fotos cruas; V4/V4.1 (sem enum `style`): óptica na prosa + `controls.colors` | Deixar subestilo comercial/HDR ativo no V3 |
| **Seedream** (5.5/5.0/4.5) | Pele limpa estilo rede social (menos poros no zoom 200%), perda de foco em prompt longo | 30-100 palavras conectadas; `slightly imperfect off-center framing, eye-level handheld camera, moderate phone-camera sharpening, visible pores and fine expression lines, realistic fabric wrinkles`; `>= 1K`; edições com invariantes primeiro + 1 mudança | Prompts longos, `< 1024 px`, `"4K"`/`"16:9"` no texto |
| **Qwen-Image** (3.0/2.1/2512) | Pele cerosa em planos abertos (VAE), bokeh distorcido na 2.1 | `2512`/`2.1`/`3.0` em ~2MP com `prompt_extend: false`; `casual snapshot, smartphone photo, natural indoor lighting, neutral color grading, preserve natural asymmetry and real skin texture, unposed`; `negative_prompt` (`waxy skin, over-smoothed face, oversaturated colors, bokeh, background blur`); local 2.1: `CFG 3.0-3.5` | `prompt_extend: true`, `CFG 1` na 2.1, omitir `negative_prompt` |

## 5. Exemplos prontos sem cara de IA (`30 a 100 palavras`)

### ChatGPT Images / OpenAI GPT Image (EN)
```text
Unposed smartphone snapshot taken by a friend across a bakery table on an overcast morning. A 38-year-old Brazilian man with messy dark hair, stubble, and a worn olive cotton t-shirt looks down stirring a half-empty cup of black coffee. Overcast window daylight from the left casts soft shadow across his far cheek, keeping the tiled wall readable in deep focus. Real matte skin with visible pores, faint redness near the nostrils, crumpled napkin, and crumbs. Color temperature 6500K, daylight neutral white balance, crisp white highlights, cool neutral shadows. Constraints: candid off-center framing, only the listed objects.
```
**Externo:** `size="1024x1536"`, `quality="high"`.

### Google Nano Banana / Agnóstico (PT-BR)
```text
Registro casual de celular na altura dos olhos em uma cozinha simples de apartamento no fim da manhã. Uma mulher de 45 anos de camiseta cinza desbotada e cabelo preso solto corta tomates sobre uma tábua de madeira marcada de uso, olhando para a faca. Luz natural de janela lateral à direita ilumina um lado do rosto e cai para o fundo mais escuro com sombras de contato sob os potes. Lente 26 mm com foco profundo, leve estouro branco na janela, pele real com leve variação de tom, poros discretos na sombra lateral e ruído fino nos cantos escuros.
```
**Externo:** proporção `4:5`, resolução `2K`.

- **Midjourney:** `Candid street photograph of a mechanic wiping grease off his hands with a faded red rag outside an open garage on a cloudy afternoon, natural skin pores, creased work shirt, looking off-camera, oil-stained sidewalk, 35mm lens, f/5.6, diffused overcast light, subtle film grain, muted true colors --ar 4:5 --raw --s 50 --no plastic skin, waxy skin, airbrushed`
- **FLUX:** `Candid 28mm handheld photograph at f/8 inside a quiet commuter train in late afternoon. A tired commuter in a wrinkled navy jacket leans against the scratched window holding a canvas tote bag. Directional window light crosses her face while the aisle falls into deeper shadow with fine luminance noise. Matte skin with visible pores, stray hairs, scuffed handrails, and fabric creases.` *(externo: `aspect_ratio="4:5"`, `guidance=2.8` no FLUX.2 `[flex]`)*
