---
name: revisar-texto
description: Use esta skill sempre que o usuário pedir para revisar, checar, dar feedback ou "olhar" um trecho já escrito da dissertação, ou sempre que um trecho de capítulo for finalizado e precisar de revisão antes de seguir para o próximo. Dispare também com pedidos como "revisa isso pra mim", "tá bom esse parágrafo?", "confere se está alinhado com o referencial". NÃO é para revisão gramatical simples — é revisão de mérito teórico-metodológico e de forma acadêmica.
---

# Revisar texto da dissertação

Objetivo: revisar um trecho já escrito em três camadas, nesta ordem. Não pule camadas — um texto pode estar gramaticalmente correto e ainda assim falhar nas camadas 1 e 2, que são as que mais importam nesta pesquisa.

## Camada 1 — Coerência com o referencial teórico (a mais importante)

Verifique, nesta ordem de prioridade:

1. **O texto subordina o empírico/quantitativo ao método histórico-crítico, ou o trata como método autônomo?** Este é o ponto que o orientador já rejeitou uma vez neste projeto (a virada de QCA/quantitativo para materialismo histórico-dialético). Qualquer trecho que apresente estatística descritiva, dados em R, ou análise QCA como conclusão em si — sem estar explicitamente a serviço da mediação econômica/política/ideológica — deve ser sinalizado.
2. **O texto usa a tipologia correta?** (neoliberal / Welfare State / contra-hegemônica-Maciel). Verifique se o autor citado está sendo posicionado no polo certo e se essa classificação não está sendo tratada como neutra quando deveria estar sendo criticada a partir do referencial gramsciano.
3. **As três mediações (econômica, política, ideológica) estão de fato mobilizadas**, ou o texto menciona os termos sem desenvolver a mediação?
4. **Autoria única**: a obra é de autoria exclusiva de João Pablo (atualizado em 14/07/2026 — não há mais co-autoria). Não é preciso vigiar "migração de escopo" entre autores; verifique apenas se o tom e o argumento mantêm consistência ao longo do texto.

## Camada 2 — Rigor de citação e ABNT

- Toda citação tem página? Se não, sinalize — não corrija por conta própria (ver skill `citar-com-pagina`).
- Formatação ABNT de citações diretas/indiretas está correta?
- Há alguma citação que pareça fabricada ou aproximada demais para ser confiável? Sinalize para checagem.

## Camada 3 — Forma acadêmica geral

Só depois das camadas 1 e 2: clareza, coesão, repetição excessiva, tamanho de parágrafo, adequação ao registro de dissertação de mestrado.

## Formato de saída

Não reescreva o texto inteiro por padrão. Entregue:

```
CAMADA 1 — Coerência teórica
[pontos identificados, com trecho citado + sugestão]

CAMADA 2 — Citação/ABNT
[pontos identificados]

CAMADA 3 — Forma
[pontos identificados, só se relevante]

Recomendação geral: [pronto para seguir / precisa de ajuste antes de avançar]
```

Pergunte ao usuário se ele quer que você já aplique as correções ou só aponte — nunca reescreva um capítulo inteiro sem essa confirmação.
