# Conferência de páginas — Capítulo 2

Verificação das citações do Cap. 2 (*Políticas Públicas e a Natureza do Estado*) contra os PDFs de `literatura/`, conforme a skill `citar-com-pagina`. Método: extração do texto paginado (`pdftotext -layout`), localização do trecho/afirmação e leitura do fólio impresso (artigos: página = página-do-PDF + deslocamento; livros: fólio lido no cabeçalho/rodapé).

**Legenda:** ✅ confere · 🔎 trecho confere mas página não verificável nesta edição · ⚠️ diverge (rever) · ⛔ sem PDF (não verificável aqui)

## Citações com PDF disponível

| # | Citação | Veredito | Observação |
|---|---|---|---|
| C1 | Maciel 2023, **p. 46** | ⚠️ **rever (sem correção clara)** | Fólio 46 confirmado (offset 0): página sobre *"trabalho como princípio educativo e politecnia"*. Busca por enunciados do método (aparência/essência, apreender o real, do abstrato ao concreto, concreticidade, condições históricas) **não retornou nenhuma ocorrência no PDF** → não há página substituta confiável. Localizar/reconsiderar (talvez a seção do método, cf. p. 19-24 citada no Cap. 5). |
| C2 | Marx 2008, **p. 47** (direta) | 🔎 trecho confere | Frase *"não é a consciência… que determina o ser social…"* localizada **verbatim**. Neste PDF (impressão 2022) a numeração começa no Prefácio, então o trecho cai em ~p. 4-5 do arquivo; **p. 47 é a paginação da edição impressa Expressão Popular 2008** (Prefácio após a Introdução ~45 p.). Conferir no impresso. |
| C3 | Souza 2006, **p. 26** (direta longa) | ✅ **confere** | Fólio 26; citação longa (*"colocar o governo em ação… traduzem seus propósitos e plataformas eleitorais…"*) presente na íntegra. |
| C10 | Kerstenetzky 2016, **p. 162** | ⚠️ **rever → sugerido p. 217-219** | Fólio 162 (políticas social-democratas/câmbio) não sustenta a afirmação. A **Seguridade Social da CF/1988** (previdência + assistência + saúde) está no **Cap. 8, p. 217-219** (*"as prescrições constitucionais no campo da seguridade social…"*). O enquadramento "pacto de desmercadorização" é síntese do autor (não verbatim) → decisão de atribuição do autor; sugestão: trocar p. 162 → **p. 217**. |
| C11 | Mascaro 2013, **p. 23-24** (direta longa) | 🔎 trecho confere | Citação longa (*"Estabelecendo-se como um continuum estrutural e relacional…"*) localizada **verbatim**. PDF é e-book (eLivros) **sem paginação impressa fiel** → p. 23-24 não verificável aqui; conferir na edição Boitempo. |
| C12 | Maciel 2013, **p. 74** | ✅ **confere** | Fólio 74 (artigo p. 74-106); *"duplo caráter da desigualdade do sistema educacional…"* na página. |
| C13 | Souza 2006, **p. 34-36** | ✅ confere | p. 34 traz a tipologia distributiva/redistributiva (Lowi); paráfrase coerente com a faixa citada. |
| C15 | Jannuzzi 2021, **p. 104** | ✅ **confere** | *"descontinuidades… cortes orçamentários"* na p. 104. |
| C16 | Jannuzzi 2021, **p. 109** | 🔎 **conferir** | A p. 109 sustenta a ideia (redesenho dos serviços sob eficiência de mercado), mas o termo *"economicista"* está em p. 102/106-107. *"fiscalismo estrito"* é formulação do autor da dissertação — **não é termo de Jannuzzi**. |
| C17 | Borja 2023, ~~p. 89~~ → **p. 84** (termo "Estado de cultura") | ✅ **corrigido** | *"O Estado de cultura, ao assumir sua função educativa, promove uma política cultural…"* está na **p. 84**. Aplicado no texto (`capitulos/02…md`). Espelhar no `.docx`. |
| C18 | Jannuzzi 2021, **p. 103** | ✅ confere | *"critérios orientadores da apreciação"*; historicidade do fazer avaliativo (p. 102-103). |
| C19 | Borja 2023, **p. 91** | ✅ confere | Aparelhos de hegemonia / consenso na faixa p. 89-91. Nota: *"austeridade"* é enquadramento do autor, não termo de Borja. |
| C6 | Silva 2023 (tese) | — | Citação geral **sem página**; nada a conferir. PDF disponível (`TESE_CINTIAL.pdf`) se for citar página. |

## Citações sem PDF na pasta — não verificáveis aqui (prioridade para conseguir o arquivo)

| # | Citação | Tipo | Urgência |
|---|---|---|---|
| C4 | **Gramsci 1968, p. 74-75** | **citação direta longa** | 🔴 Alta — citação direta com página; precisa do PDF para conferir |
| C7 | Bedin e Schonardie 2024, p. 5 | indireta | 🟡 Média |
| C8 | Bedin; Schonardie 2024, p. 1 | indireta | 🟡 Média |
| C9 | Occhi et al. 2022, p. 11 | indireta | 🟡 Média |
| C5 / C14 | Hall e Taylor 2003 (e p. 11) | indireta | 🟢 Baixa |

## Resumo

- **7 conferem** (✅): C3, C12, C13, C15, C18, C19 e — pela ideia — C13.
- **2 trechos conferem, página não verificável nesta edição** (🔎): C2 (Marx, edição), C11 (Mascaro, e-book). C16 a conferir.
- **3 divergências** (⚠️): **C17 Borja p. 89 → p. 84 corrigido** ✅; **C10 Kerstenetzky p. 162 → sugerido p. 217**; **C1 Maciel 2023 p. 46 sem correção clara** (localizar).
- **6 sem PDF** (⛔): destaque para **C4 (Gramsci, citação direta)**, que deveria ser conferida.

### Ações sugeridas
1. ✅ **C17 corrigido** (Borja → p. 84) no `.md` — **replicar no `.docx`** (buscar "BORJA, 2023, p. 89" → "p. 84").
2. **C10 Kerstenetzky**: decidir se troca p. 162 → **p. 217** (CF/1988 Seguridade Social, Cap. 8).
3. **C1 Maciel 2023**: localizar a página real do enunciado do método (não encontrada por busca).
4. **Conseguir o PDF de Gramsci (1968)** para conferir a citação direta da p. 74-75.
5. Para Marx (p. 47) e Mascaro (p. 23-24), confirmar na **edição impressa** citada.
