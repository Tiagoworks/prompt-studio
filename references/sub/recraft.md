# Recraft (V4.1 / V4)

## O que muda na prática

- **Curto para logos vs. longo para cenas:** mantenha prompts de **logo e ícone abaixo de 200 caracteres** com termos geométricos precisos (`uniform monoline stroke`, `wide white margin`) para vetores limpos; reserve prompts longos para cenas com múltiplos elementos e posições rígidas. Em V4/V4.1, use `controls` (`colors` e `background_color`) e omita campos legados (`style`, `negative_prompt`, `text_layout`, `use_gradient`).
- **Consistência de marca com `style_id`:** crie um estilo com 3 a 5 referências coesas de assuntos variados e passe `style_id` **ou** `style_reference_urls` em **Parâmetros externos**, com `style_match: "precise"` para famílias rígidas de ícones e `"flexible"` para trocar paleta. Com `style_id` ativo, descreva apenas o novo sujeito no prompt.
- **Referências e vetorização limpa:** envie referências em `PNG` (exporte `.svg` para PNG antes). Para SVG nativo, peça respiro óptico (`"símbolo centralizado com margem branca ampla ao redor"`), formas geométricas fechadas, traço uniforme e cores chapadas. Na vetorização (`vectorize`), use `shape_stacking: "cut_out"` para corte de vinil/serigrafia ou `"hierarchical"` para edição visual, normalizando `stroke-width` e `viewBox` antes de publicar.

## Exemplos aplicados

Ícone SVG (abaixo de 200 caracteres):

```text
Ícone vetorial plano de xícara de café com vapor curvo, centralizado com margem branca ampla, traço monolinear marrom #3E2723 e interior bege #E6CCB2 sobre branco #FFFFFF.
```

**Parâmetros externos:** `recraftv4_1_vector`, saída `SVG`, proporção `1:1`.

Geração seguinte na mesma família usando o `style_id` salvo:

```text
Croissant folhado visto de lado, centralizado com 20% de respiro.
```
