# Level Design e Bloqueio 3D

Regras compactas (100% positivas) para fases e cenários em 3 etapas encadeadas. Para cartografia/mapas ilustrados use `mapas.md`; para storyboards use `quadrinhos-e-storyboards.md`.

- **Etapa 1 (Mapa 2D *top-down*):** projeção ortográfica plana de cima definindo *landmark* central, caminho principal largo, rotas laterais com cobertura e plataformas elevadas em paleta sólida limpa pronta para rótulos externos.
- **Etapa 2 (Corte 3D ou *Greybox* usando `Imagem 1`):** preserve 100% das paredes, caminhos, rampas e elevações da `Imagem 1` em corte isométrico 30° ou *blockout* 3/4 de volumes primitivos em argila cinza fosca uniforme (`#9CA3AF`) sob luz difusa.
- **Etapa 3 (Keyframe de atmosfera usando `Imagem 1` *greybox*):** mantenha geometria, câmera e silhuetas idênticas à `Imagem 1`, aplicando apenas materiais, vegetação, iluminação direcional e profundidade atmosférica.
- **1 câmera por peça:** declare uma única projeção (`top-down ortográfico`, `corte isométrico 30°`, `elevada 3/4` ou `3ª pessoa`) e mantenha a mesma proporção da `Imagem 1` nas etapas encadeadas.
- **Parâmetros externos:** `16:9` ou `1:1`, `2K`, `PNG`.
