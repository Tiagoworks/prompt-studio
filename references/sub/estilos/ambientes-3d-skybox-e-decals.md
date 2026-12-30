# Skyboxes 360°, Decals, Folhagem, Luz Projetada e Overlays 3D

Regras compactas (100% positivas) para mapas complementares de ambiente, projeção e câmera em engines 3D.

- ***Skybox* 360° equiretangular (`2:1`):** panorama contínuo com horizonte perfeitamente reto no centro vertical (`50%`) e polos suaves para projeção esférica/cubemap.
- ***Decals*, folhagem e transições:** vista ortográfica plana de cima/frente sob luz difusa uniforme; *decals* e *alpha cards* de folhagem com margem livre esfumando para PNG RGBA transparente; faixas de transição fundindo dois materiais em alinhamento horizontal contínuo.
- **Variantes de clima/hora (`Imagem 1`):** ancore a textura aprovada como `Imagem 1`, preservando 100% da posição, escala e emendas enquanto altera apenas iluminação, paleta e brilho superficial.
- ***Light cookies*, overlays e *screen wipes*:** *light cookies* em branco puro sobre moldura `#000000`; overlays de lente/câmera (`16:9`) contornando apenas as 4 bordas com centro 100% transparente RGBA; *screen wipes* em degradê contínuo de `#FFFFFF` a `#000000` para shader de transição.
- **Parâmetros externos:** `2:1` (*skybox* 360°), `1:1` (*decals*, folhagem, transições, *light cookies*), `16:9` (overlays e *screen wipes*), `2K`, `PNG`.
