# Meta Muse Image

Escolha **Meta Muse Image 2.0** (`muse-image-2.0`) para texto curto legível, infográficos, gráficos, QR codes funcionais e composição com múltiplas imagens de referência. Escreva em prosa conversacional com layout explícito.

## O que muda na prática

- **Prosa conversacional com layout claro:** escreva em frases naturais como se falasse com um diretor de arte, descrevendo mídia, luz, posição dos elementos (esquerda para a direita) e cada texto visível entre aspas duplas uma única vez.
- **Dimensões e referências (`@Image1`..`@Image10`):** informe `size` em pixels `"WxH"` (`1:4` a `4:1`, entre `262.144` e `4.608.000` px) ou `"auto"` (omita ratios como `"16x9"` e omita `seed`, que é incompatível). Em edição/composição, cite até **10 referências** como `@Image1`..`@Image10` com função explícita para cada uma.
- **Séries coerentes e estilização:** ancore personagem e cenário por referência e repita as mesmas palavras de estilo em todos os quadros. Ao estilizar uma foto real, instrua preservar os traços estruturais (sobrancelhas, nariz, olhos, corte de cabelo e óculos).
- **Exposição antes de textura e limites práticos:** em fotos reais, descreva onde altas luzes perdem microdetalhe e sombras perdem textura (`bright skin patches lose fine detail, deep clothing folds lose texture`) + contato físico (`feet press visibly into the ground`), evitando `"Make it realistic"` ou EXIF solto. Mantenha sujeitos originais (celebridades e marcas protegidas são bloqueadas) e posições exatas contra rearranjo.

## Exemplo aplicado

```text
Fotografia editorial 35 mm com luz lateral suave de manhã em estúdio claro. Organize os três produtos em uma fileira limpa da esquerda para a direita sobre mesa de madeira clara, espaçados de forma uniforme: à esquerda o frasco de @Image1 com etiqueta manuscrita "R$ 89", no centro a caneca de @Image2 com etiqueta "R$ 120" e à direita o caderno de @Image3 com etiqueta "R$ 145". Mantenha idênticos as cores, as texturas e o formato original de @Image1, @Image2 e @Image3.
```

**Parâmetros externos:** `muse-image-2.0`, imagens de referência anexadas (`@Image1`..`@Image3`), `size: "1536x1024"`, `output_format: "png"`.
