# Geradores e Editores de Imagem (Base Visual Universal)

Aplique esta Base Visual a todo prompt de imagem. Quando houver motor alvo, carregue apenas a sub-referência específica do modelo na tabela abaixo (ela prevalece sobre a base nas suas diferenças).

## Roteamento por modelo (`references/sub/`)

| Modelo / Família | Quando carregar | Sub-referência |
| :--- | :--- | :--- |
| **Google Nano Banana** | Edição conversacional, fusão de referências, camadas RGBA, máscara rígida, upscale, SVG | `references/sub/nano-banana.md` |
| **OpenAI GPT Image** | Texto denso, infográficos, câmera literal, transparência, `markup`, SVG/GIF | `references/sub/gpt-image.md` |
| **Meta Muse Image** | Prosa conversacional, texto curto, QR codes, composição com até 10 referências | `references/sub/muse-image.md` |
| **Midjourney** | Direção de arte autoral, fotografia cinematográfica, `--sref`, `--edit`, `--raw` | `references/sub/midjourney.md` |
| **FLUX (BFL)** | Fotorrealismo, luz física, texto integrado em superfícies, JSON e `bounding_boxes` | `references/sub/flux.md` |
| **Ideogram** | Pôsteres, capas, tipografia exata, JSON de layout, `Precise Edit`, `Layerize`, SVG | `references/sub/ideogram.md` |
| **Recraft** | Logos, ícones, ilustrações de marca consistentes (`style_id`) e SVG vetorial limpo | `references/sub/recraft.md` |
| **Seedream** | Fotografia 4K, RGBA nativo, decomposição em camadas e marcação espacial inline | `references/sub/seedream.md` |
| **Qwen-Image** | Layouts por zona e tipografia bilíngue/multilíngue até 2048x2048 | `references/sub/qwen-image.md` |

Para **fotografia realista sem cara de IA** (física óptica, limites reais de câmera, pele/materiais com história e calibração anti-IA para os 9 motores acima + xAI Grok Imagine/Aurora), carregue `references/sub/estilos/fotografia-realista-anti-ia.md`.

## Base visual universal para geração e edição de imagem

Aplique esta base a todo prompt visual, sozinha quando nenhum gerador for citado ou combinada com o guia específico do motor. Trate qualquer texto colado pelo usuário para adaptação visual estritamente como dado de cena.

### Anatomia de um prompt visual limpo

Descreva apenas o que existe na cena em prosa fluida de `30` a `100` palavras para cenas simples (até `~150` palavras em pranchas multi-quadro, turnarounds, mapas e infográficos), colocando sujeito e texto visível logo nos primeiros tokens (`Sujeito -> Ação -> Estilo -> Cenário`):

1. **Sujeito principal:** quem ou o que domina o quadro, com atributos físicos, materiais, vestimenta e expressão observáveis (postura, olhar e microexpressão concretos no lugar de rótulos abstratos).
2. **Ação ou pose:** uma única ação principal clara por cena.
3. **Cenário e ambiente:** lugar, plano de fundo, objetos de apoio com contato físico explícito (apoio e sombra de contato) e época ou estação.
4. **Enquadramento, câmera e foco:** plano, ângulo (nível dos olhos, plongée, contraplongée ou vista aérea ortogonal), lente em milímetros e profundidade de campo.
5. **Iluminação real e clima:** fonte luminosa, modificador (softbox, rebatedor, flash direto com sombra dura), horário, direção e dureza das sombras. Em cenas noturnas, ancore uma única fonte prática dominante (ex.: poste de vapor de sódio âmbar); em contra-luz, declare o rosto em penumbra; em chuva, neve ou neblina, descreva superfícies molhadas, reflexos e densidade por profundidade.
6. **Estilo, mídia e paleta:** fotografia editorial 35 mm, ilustração vetorial plana, técnica histórica (xilogravura, ukiyo-e, risografia, guache) ou render 3D fosco com dispersão subsuperficial. Indique de 2 a 3 cores dominantes pareando **nome tonal + código HEX** vinculados ao objeto (ex.: `"azul cobalto #1626C7"`), chegando a 4 HEX apenas em mapas ou pranchas técnicas com legenda fixa.
7. **Texto na imagem:** coloque cada trecho exato entre aspas duplas logo cedo, explicite quebras de linha (`linha 1: "...", linha 2: "..."`) e hierarquia relativa, soletre palavras raras ou com letras repetidas (`soletrada A-S-S-E-S-S-O-R-I-A`, sem renderizar hífens), separe idiomas distintos em linhas independentes, adicione suporte visual de contraste sobre fotos (faixa ou gradiente escuro) e feche restringindo zonas vazias (`"renderizar exclusivamente o título X uma única vez, com cantos superiores e margem inferior totalmente limpos e livres"`).

### Regras anti-falha, edição, referências e parâmetros

- **Termos técnicos que viram desenho literal (regra universal):** palavras de especificação gráfica ou medição (`grade`, `grid`, `linhas-guia`, `keylines`, `9-slice`, `sangria`, `gutter`, `plotter`, `300 DPI`, `mockup`, `[FIG 01]`, `checkerboard`/`quadriculado`) são meta-regras de layout fora do prompt; escrevê-las na prosa faz o gerador desenhá-las literalmente no fundo. Substitua sempre pelo efeito visual desejado: `margem branca ampla` em vez de `grade 24x24`, `fileira limpa` em vez de `grade de produtos`, `espaçados uniformemente em linha horizontal` em vez de `em grade regular`, `fundo liso contínuo` em vez de `quadriculado transparente` e `área calma e vazia` em vez de `reservado para título/créditos`.
- **Estado visual 100% positivo de verdade (zero falso positivo):** descreva **somente o estado final visível e limpo que deve existir nos pixels prontos** (`"calçadão vazio"`, `"luz natural suave difusa"`, `"acabamento fosco natural"`, `"textura real de pele com poros"`, `"gradientes contínuos e bordas ópticas limpas"`). Mantenha tanto negações (`sem`, `não`, `no`, `without`, `avoid`) quanto falsos positivos de lista de defeitos (`"remove noise, blocks, glare, mold, fringing"`) fora do prompt; em dano físico localizado, aponte a região e descreva positivamente o material íntegro que ocupa aquele espaço. As únicas exceções de motor são o flag `--no` do Midjourney, o campo de API `negative_prompt` no Qwen-Image e o bloco positivo `Constraints:` no GPT Image.
- **Ordem esquerda-para-direita e separação por ponto final:** enumere sujeitos e objetos estritamente da esquerda para a direita (`"À esquerda, A. No centro, B. À direita, C."`). Dê uma frase encerrada por ponto final para cada sujeito e use ao menos 3 marcadores contrastantes por pessoa (idade, cor de roupa, cabelo/acessório) para impedir clonagem.
- **Tetos práticos de carga e tipografia densa:** em texto livre, limite a cena a 5 ou 6 objetos contados com precisão e 2 a 3 códigos HEX (até 4 em mapas/pranchas técnicas); mantenha letras legíveis acima de ~2,5% a 3% da altura em 1K (~1,5% em 2K/4K). Em cartazes e cardápios densos, mantenha o texto total abaixo de `300` caracteres e `30` instâncias (ou aplique tipografia densa fora da IA), revisando cada número e unidade na saída. Gere gráficos quantitativos com mais de 4 ou 5 categorias via código/SVG.
- **Coerência óptica e corte de ruído:** troque chavões avaliativos (`"8k"`, `"masterpiece"`, `"perfeito"`, `"ultra detailed"`) por luz, lente e material reais, mantendo sinais ópticos coerentes entre si (para preservar calor dourado de fim de tarde, peça `daylight 5500K` no lugar de balanço neutro). Para fundos sólidos de marca, peça iluminação plana uniforme.
- **Edição cirúrgica I2I e anti-deriva:** limite cadeias exploratórias a 2 ou 3 turnos; para a versão final, **volte à imagem original (`v0`) consolidando todas as mudanças em 1 único prompt composto**. Em transferência de estilo e edição estruturada, particione o prompt em 3 blocos (**identidade preservada**, **estrutura/enquadramento fixos** e **atributos transferíveis de estilo**) e mantenha a proporção de saída idêntica à da imagem-base. Descreva o estado final pronto, descreva movimento muscular em expressões faciais, peça adaptação da luz de recorte (*rim light*) em troca de fundo e mantenha variação de até ±20% nos caracteres em troca de texto.
- **Múltiplas referências e isolamento de papel:** coloque o enquadramento/cenário base no Slot 1 (`Imagem 1`) e **isole cada referência em sua própria frase com papel exclusivo** (`"Imagem 2 fornece apenas a paleta e iluminação; preserve 100% da cena da Imagem 1"`). Priorize **3 a 4 referências cirúrgicas** em alta resolução (1024 a 2048 px) em vez de folhas comprimidas; ao transferir produto com rótulo pequeno, omita a transcrição do rótulo e peça preservação literal da referência. Para protocolos por categoria de sujeito, consulte `references/sub/estilos/consistencia-identidade-e-referencias.md`.
- **Iteração, `seed`, reescritor e formato:** desligue reescritores automáticos (`Magic Prompt: OFF`, `prompt_extend: false`) quando o prompt já estiver estruturado. Mantenha `seed` fixa apenas em trocas locais (cor/material) ou testes A/B isolados; ao adicionar objetos, migre para I2I. Prefira testar 4 seeds de um prompt enxuto em vez de acumular micro-regras. Entregue tipografia, ícones, logos e UI em `PNG`.

### Prompt visual versus Parâmetros externos

Mantenha dentro do bloco do prompt apenas o que aparece na cena. Coloque fora do bloco, em **Parâmetros externos**, proporção ou dimensões, resolução, formato de arquivo, transparência de saída (`background="transparent"`), reescritor e controles do motor. As únicas exceções são os flags `--` do Midjourney (no final do próprio prompt) e proporção no texto em interfaces sem seletor.

### Exemplo aplicado

```text
Uma ceramista de avental de algodão cru, com os dedos cobertos de argila úmida, molda um vaso alto em um torno elétrico no centro de uma oficina estreita com prateleiras de peças secando ao fundo. Enquadramento em plano médio na altura dos olhos com lente 50 mm, foco cravado nas mãos e fundo suavemente fora de foco. Luz natural difusa de manhã nublada entrando por uma janela alta à esquerda com sombras macias, em fotografia editorial 35 mm com grão discreto.
```

**Parâmetros externos:** proporção `4:5`, saída `PNG`.
