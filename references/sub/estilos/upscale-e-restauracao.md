# Upscale, Image Enhancement e Restauração de Fotografias Reais

Guia 100% positivo para melhorar qualidade, recuperar nitidez e restaurar fotografias reais em editores multimodais. Descreva **somente o estado final visível e limpo nos pixels prontos**.

## 1. Fluxo seguro em chat (metade preservação + metade estado limpo)

1. **Envie o maior original disponível** e declare preservação exata de proporção, enquadramento, identidade, expressão, idade, roupas, cores e iluminação (ao colorizar foto P&B, preserve corte das roupas e direção da luz original no lugar das cores).
2. **1 mudança por turno, limpando antes de ampliar:** restaure textura/luz/cor na resolução original primeiro; amplie por último (`2x` em retratos/rostos, `4x` só em paisagens/arquitetura).
3. **Olhos cobertos e grupos:** envie uma segunda foto nítida (`Image 2`) quando reflexo ou piscada cobrir olhos; em fotos de grupo, nomeie a posição de cada pessoa e refine 1 rosto ou 1 mão por turno.
4. **Limites físicos e controle de desvio:** troque palavras plásticas (`flawless`, `smooth skin`, `porcelain`, `skin sheen`) por `natural dry matte skin finish, realistic subtle skin texture`. Em texto conhecido, passe a frase exata entre aspas; em áreas estouradas (`clipped`/`crushed`) ou texto ilegível, avise sobre reconstrução probabilística. Confira em zoom `100%`.

## 2. Fórmula-mãe + módulos positivos por cenário

Combine a fórmula-mãe com **1 módulo da tabela abaixo** (1 objetivo por turno). No turno separado de colorização de foto P&B, troque `clothing, colors, and lighting` por `clothing cut and original lighting direction`.

```text
Use the uploaded photograph as the sole identity reference and preserve exact original aspect ratio, framing, facial features, expression, age, hair, clothing, colors, and lighting. Apply a subtle photographic restoration so the image displays [MÓDULO DO CENÁRIO ABAIXO].
```

| Cenário da foto real | Módulo positivo pronto (estado final limpo) |
| :--- | :--- |
| **Qualidade geral / nitidez fiel** | `clean optical clarity in an edge-to-edge full-frame photograph, natural dry matte skin finish with soft diffused light reflection, realistic subtle skin texture, authentic fabric weave, crisp straight edges, fine individual hair strands, crisp eye catchlights, and natural subtle film grain left intact` |
| **Baixa resolução / mensageiro** | `clean natural resolution suitable for web viewing with authentic broad textures in clothing, hair, and surfaces, gentle 2x clarity around faces, and naturally soft distant tiny faces and distant signs faithful to the original` |
| **Foto escura / ruído de ISO** | `clean balanced shadow tones with neutral white balance, gentle lifted shadow detail, smooth clean midtones, and fine organic luminance film grain preserving real skin, hair, and fabric texture` |
| **Compressão JPEG** | `smooth continuous gradients across sky and flat walls, clean transitions around contours, and crisp natural fine edges on eyelashes, hair strands, fabric weave, and straight lines` |
| **Desfoque de movimento / foco** | `crisp natural optical focus on the main subject aligned along the subtle horizontal motion plane, realistic edge definition, authentic skin texture, and naturally soft background depth of field` |
| **Reflexo em óculos (`Image 2` opcional)** | `clear transparent eyeglass lenses with subtle natural glass depth revealing sharp natural eyes (matching the exact eye shape, color, and gaze from Image 2), keeping the original frames, face, and grain identical` |
| **Contraluz (*backlit*) e *haze*** | `clear contrast across the subject's face lit by soft directional fill light from camera-left, controlled bright window background, natural midtones, dimensional shadows, and smooth highlights` |
| **Aberração cromática** | `clean achromatic optical edges with true neutral color alignment along tree branches, roof lines, and window frames, preserving exact architectural geometry and sharp natural contours` |
| **Produto real / e-commerce** | `crisp commercial clarity with true product color, authentic material finish, exact stitching and hardware, intact contact shadow, neutral studio white balance, and sharp original logo lettering with identical stroke thickness` |
| **Texto borrado conhecido** | `crisp, legible typography reading "[TEXTO EXATO AQUI]" on the [surface], matching the original font style, perspective, letter spacing, and alignment faithfully` |
| **Foto tirada de tela** | `clean direct-capture clarity across the display with uniform solid colors, smooth gradients, sharp interface elements, and crisp readable text` |
| **Foto impressa / scan** | `a flat, straight full-frame restoration cropped strictly to the printed photograph itself, with smooth continuous photographic tones, clean uniform surfaces, and natural authentic detail` |
| **Foto antiga com mofo / riscos / vinco** | `an intact archival print surface with clean uniform tones across [damaged region], crisp eye focus, authentic fabric texture, and balanced tonal contrast` |
| **Foto colorida desbotada** | `balanced natural daylight colors with an authentic sky, natural foliage, neutral whites, and realistic skin tones while retaining the soft print look of the era` |
| **Foto P&B antiga amarelada** | `pure monochrome darkroom tonality with clean neutral whites, balanced silver grays, deep detailed blacks, and authentic original film grain` |
| **Colorização de época (turno separado)** | Anos 50: `realistic 1950s Kodachrome film tonality, natural dry matte skin finish with authentic skin tones, muted vintage pigments across [clothing and scene materials], and original film grain intact` / Anos 70: `subtle warm 1970s faded Ektachrome film colors, natural dry matte skin finish, muted era pigments` / Séc. XIX: `authentic understated sepia or delicate hand-tinted archival print tone` (ou adapte para `[período/filme-alvo]`) |

- **Upscalers dedicados:** modo fiel com campo de texto vazio ou mínimo, trava de cor ativa e baixa criatividade.
- **Parâmetros externos:** preservar proporção original da foto, saída `PNG` lossless na resolução nativa (eventual upscale `2x` só em turno separado posterior).
