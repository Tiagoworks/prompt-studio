# Consistência de Identidade, Multi-Referência e Câmera

Moldes funcionais genéricos (100% positivos) para manter a mesma aparência de pessoas, personagens, animais, objetos, equipamentos (*hard-surface*) ou cenários em múltiplas cenas, ângulos e iluminações.

## Regras anti-deriva

- **Âncora limpa (`v0`):** foto/arte frontal ou 3/4 nítida (`>= 1024 px`), luz difusa uniforme e fundo neutro (`#EAECEF` ou `#808080`). Em folhas (*character sheets*), recorte a vista mais próxima do ângulo desejado antes de enviar.
- **Ordem esquerda para direita + teto de 3 a 4 sujeitos:** suba as referências na mesma ordem espacial do quadro (`Imagem 1` = esquerda, `Imagem 2` = centro, `Imagem 3` = direita), nomeando cada imagem com papel exclusivo e repetindo descritores concretos em vez de pronomes.
- **1 variável por turno + retorno ao master:** altere apenas roupa, ângulo ou cenário por rodada, ramificando sempre a partir do master aprovado (`v0`).
- **Âncoras específicas:** pessoas reais (5 a 6 traços ósseos fixos, giros <= `30°` de foto única); animais (manchas assimétricas por `viewer's left`/`viewer's right`); produtos (frente e verso + escala por mão adulta + HEX no substantivo); *hard-surface* (8 a 12 invariantes contáveis); cenários (contra-plano exige greybox 3D).

## Moldes funcionais

| Caso de consistência | Molde positivo genérico |
| :--- | :--- |
| **Pessoa real (nova cena e luz)** | `Use Image 1 exclusively as the permanent person identity reference and preserve the exact bone structure, eye spacing, nasal bridge, jawline, apparent age, skin tone, natural pores, hairline, and body proportions identically. Place the person from Image 1 in [new scene and action], wearing [new attire], captured on a [lens] camera with [lighting] reflecting consistently across skin and hair.` |
| **Personagem estilizado (roupa + ação)** | `Use Image 1 exclusively for the [style] character face, hair silhouette, distinguishing marks, body proportions, and rendering style. Dress the character from Image 1 in [new outfit and materials], posed in [action] inside [environment and lighting], preserving exact facial identity and style.` |
| **Animal individual (manchas assimétricas)** | `Use Image 1 exclusively as the exact individual animal identity reference and preserve coat pattern, spot boundaries, ear shape, eye color, and proportions identically. Place the animal from Image 1 in [scene and pose], keeping [specific viewer's left/right markings and paw heights].` |
| **Objeto / produto em nova luz** | `Use Image 1 exclusively as the exact product identity reference and preserve silhouette, [color + HEX], material finish, proportions, and crisp label "[exact label]" identically. Show [adult hand gripping / placement on surface] in [lighting] with accurate real-world scale and contact shadow.` |
| **Equipamento *hard-surface* (1ª pessoa)** | `Use Image 1 exclusively as the exact geometry reference and preserve [main finish + HEX], [countable structural invariants], and engraved "[marking]" identically. Render a first-person view showing hands gripping [handle/grip] in the lower right foreground aimed toward [environment].` |
| **Múltiplos sujeitos (esquerda -> direita)** | `Compose a [lighting and setting] photograph combining three separate identity references from left to right. On the left, [subject from Image 1]. In the center, [subject from Image 2]. On the right, [subject from Image 3]. Shared [directional light] unifies shadows and reflections across all three subjects.` |
| **Cenário (troca de hora / clima)** | `Use Image 1 as the strict architectural geometry and camera reference and preserve exact camera position, focal length, doorway placement, window count, and furniture positions identically. Shift lighting to [target time of day / weather], casting [new shadows and highlights] while keeping every structural edge aligned with Image 1.` |

**Parâmetros externos:** `1:1` ou `4:5` (âncoras isoladas), `16:9` ou `3:2` (cenas multi-sujeito, FPV e cenários, preservando a proporção da `Imagem 1`), `2K`, `PNG`.
