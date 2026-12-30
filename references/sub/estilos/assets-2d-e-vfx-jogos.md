# Assets 2D, Animação e VFX

Para *pixel art* estrito use `sprites-e-pixel-art.md`; para *turnarounds* de identidade use `character-sheets.md`; para HUD use `ui-hud-e-diegeticos-jogos.md`.

- **Fundo por uso:** transparência via parâmetro externo (`background="transparent"`, `PNG` RGBA) para *tiles*, *parallax*, sprites, peças de *rig* 2D e fumaça; preto puro `#000000` para VFX luminosos (*additive/screen*); cinza neutro `#EAECEF` para retratos, expressões e poses.
- **Cenário 2D:** *map tiles* isométricos em losango com borda lateral espessa e luz difusa superior esquerda; camadas de *parallax* em horizonte nivelado com silhueta superior nítida sobre céu aberto limpo (transparência via parâmetro externo).
- **Personagem 2D e folhas ilustradas:** retratos do peito para cima com respiro superior; folhas de expressões (duas fileiras de três), poses (4 silhuetas lado a lado) e *sprite sheets* (6 quadros com pés alinhados no mesmo nível horizontal) travando proporção, traço, paleta e roupa sobre superfície puramente visual e limpa; peças para *rig* 2D (*cutout*) separadas com pontas arredondadas de sobreposição nas juntas.
- **VFX:** partícula única centralizada no pico de intensidade com queda radial suave até `#000000`; *flipbooks* em arranjo 2x2 espaçado uniformemente (ignição -> expansão -> pico -> dissipação) sobre `#000000`; *trails*/feixes horizontais contínuos de ponta a ponta no centro vertical com margens superior/inferior em `#000000`.
- **Parâmetros externos:** `1:1` (*tiles*, retratos, partícula única, *cutout*), `16:9` ou `21:9` (*parallax*, expressões, poses, *sprites*, *flipbooks*, *trails*), `2K`, `PNG`, `background="transparent"` quando recortado.
