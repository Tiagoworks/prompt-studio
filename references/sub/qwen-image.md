# Qwen-Image (3.0 / 2.1)

## O que muda na prática

- **Idioma e orçamento:** escreva todas as instruções do prompt em um único idioma (inglês ou chinês têm maior fidelidade; revise acentos PT-BR na saída), reservando um segundo idioma apenas para **texto literal entre aspas duplas** que deva aparecer desenhado na peça. Mantenha o prompt abaixo de `4.500` tokens; saída real de `512x512` até `2048x2048` (`1:8` a `8:1`, `PNG`), com texto legível até `10 px`.
- **Referências, transparência e reescritor:** `qwen-image-3.0` aceita **1 a 3 imagens** e `negative_prompt`; para 4 a 10 referências ou transparência alfa automática, escolha `qwen-image-2.1`. Mantenha `prompt_extend: false` em produção estruturada (se ativar em I2I, use `prompt_extend_mode: "direct"`, deixando `"agent"` apenas para T2I). Use `size` com `x` (`1536x2048`) no formato OpenAI e `*` (`1536*2048`) na DashScope. Em fotos reais, use `negative_prompt` contra pele cerosa/bokeh artificial (`waxy skin, over-smoothed face, bokeh, background blur`) e `CFG 3.0-3.5` na 2.1 local (nunca `CFG 1`).

## Exemplo aplicado

```text
Cardápio vertical impresso em papel off-white de textura leve.
Topo: título centralizado em azul-marinho #12263A "CASA DO RAMEN" e, na linha abaixo, o subtítulo em caracteres japoneses "ラーメンハウス".
Centro: foto de topo de uma tigela preta de ramen com ovo marinado, cebolinha picada e caldo dourado, cercada por margem ampla.
Rodapé: faixa estreita azul-escura #12263A com texto branco "ABERTO TODOS OS DIAS • 11h ÀS 22h".
Acabamento: fotografia gastronômica editorial com luz natural lateral combinada com diagramação gráfica plana.
```

**Parâmetros externos:** `qwen-image-3.0`, `size: "1536*2048"` (DashScope) ou `"1536x2048"` (OpenAI-compatible), `prompt_extend: false`, formato `PNG`.
