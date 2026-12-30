# UI, HUD e Gráficos Diegéticos

Regras compactas para elementos de interface, HUD e gráficos in-world, agnósticas de gênero. Para silhueta e escala de ícones vetoriais, consulte também `logos-e-icones.md`.

- **Escala reduzida (`32px`/`64px`):** ícones, cursores e *input prompts* pedem silhueta simples, contorno nítido, alto contraste e margem livre generosa (transparência via parâmetro externo; preto `#000000` em miras aditivas).
- **Peças separáveis e estados:** mostradores analógicos (*gauges*) com visor e ponteiro lado a lado; componentes em estados alinhados em coluna com dimensões idênticas (normal, hover brilhante, pressionado escuro, desativado dessaturado); painéis expansíveis com cantos simétricos arredondados e bordas retas paralelas (mantenha o termo `9-slice` como meta-regra fora do prompt).
- **Telas, placas e documentos:** telas diegéticas frontais de borda a borda em fundo escuro neutro de alto contraste (ex.: `#12161E`) com indicadores limpos; placas e sinalização frontais sob luz difusa; documentos de topo reto sobre `#EAECEF` com no máximo 1 a 3 palavras literais ou blocos visuais limpos para texto real na engine.
- **Peças complementares (quando aplicável ao projeto):** molduras verticais com janela superior escura limpa e caixa inferior lisa (separadas da arte interna); minimapa *top-down* circular de alto contraste; emblema plano simétrico; *bitmap font* em fileiras uniformes (`0-9`, `+ - % !`); tutorial em 3 passos esquerda -> direita com setas claras.
- **Parâmetros externos:** `1:1` (ícones, painéis, minimapa, mira, emblema, *gauge*, tela), `16:9` (estados, *bitmap font*, *inputs*, tutorial, cursores), `2:3` (molduras verticais, documento), `2K`, `PNG`, `background="transparent"` quando recortado.
