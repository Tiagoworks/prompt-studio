# Produto, Embalagem e E-commerce

- **Fidelidade de rótulo:** recomponha por máscara sobre a foto original quando o rótulo precisar ser pixel-idêntico; em microtexto gerado, use resolução `2K`/`4K`.
- **Perfil Marketplace vs. recorte transparente:** marketplaces (ex.: Amazon) exigem **JPG opaco `#FFFFFF`** (`2000x2000`, `>=85%` de preenchimento) e lente `85 mm` (`f/5.6`). Para recorte em PNG transparente, passe `background="transparent"` em parâmetros externos e descreva o produto isolado com alças vazadas e bordas recortadas limpas.
- **Sombra e materiais reais:** descreva a sombra de contato com métrica física (`mais escura sob a base, dissolvendo em cerca de um terço da largura`), traduzindo ângulos em linguagem fotográfica natural (ex.: `vista três quartos elevada`) e acabamento real de vidro, metal, tecido, plástico ou papel.
- **Entrada *image-to-3D* (quando aplicável):** se a foto do produto servir para reconstrução 3D (`f/8` a `f/11`, `70% a 90%`, stand-in fosco para vidro/cromado, `PNG 1024 px+`), siga o protocolo único em `references/sub/estilos/assets-3d-e-props-jogos.md`.
- **Parâmetros externos:** `1:1`, `4:5` ou `16:9`, `2K`, `PNG` (ou `JPG` `#FFFFFF` para marketplace).
