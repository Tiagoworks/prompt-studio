# Sprite Sheets e Pixel Art de Jogos

- **Escala e paleta:** defina a estética de pixel art 2D em proporção nativa (ex.: `64x64`) e limite explícito de paleta (`16 cores indexadas` ou paleta de referência). Este é o único guia em que citar `pixel art` e blocos quadrados de borda dura faz parte da estética desejada.
- **Nitidez *nearest-neighbor*:** peça blocos de pixels uniformes de borda dura, contorno binário escuro de `1 px` e aglomerados sólidos de cor sobre fundo liso contínuo; redimensione apenas em múltiplos inteiros (`2x`, `3x`, `4x`) por *nearest-neighbor* fora da IA.
- **Alinhamento de quadros:** centralize cada quadro em fileira horizontal da esquerda para a direita com amplo espaço livre uniforme ao redor e pés apoiados no mesmo nível vertical (evite pedir linhas desenhadas de base ou caixas visíveis).
- **Roteamento:** use geradores gerais para conceito de silhueta e ferramentas dedicadas com *grid-snap* para spritesheets finais de engine.
- **Parâmetros externos:** `1:1` ou `16:9` (folha de 4 a 8 quadros), `PNG` RGBA (`background="transparent"` quando suportado).
