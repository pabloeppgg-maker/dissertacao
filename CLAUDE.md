# CLAUDE.md — Dissertação PPGPP/UNIR

Este arquivo é carregado em toda sessão. Contém o que não pode ser esquecido ou reinterpretado a cada conversa. Não repita este conteúdo em prompts — ele já está disponível.

## Sobre o projeto

Dissertação de mestrado em Políticas Públicas (PPGPP/UNIR), de João Pablo Claudino Lima, co-autoria com Abner, sob orientação compartilhada.

**Título:** "Políticas Públicas e Sustentabilidade Social: Um Estudo Comparativo entre os Custos do Bolsa Família e o Investimento em Educação Integral no Estado de Rondônia."

**Comparação central:** Programa Bolsa Família (federal, transferência de renda) x Programa de Educação Integral — PEI (estadual, institucionalizado pela Lei Complementar nº 1.214/2023), aplicado nos 52 municípios de Rondônia.

**Divisão de autoria:**
- Capítulo 1 (políticas públicas): João Pablo
- Capítulo 2 (sustentabilidade social): Abner
- Demais capítulos: co-autoria

Se um trecho de um capítulo parecer estar migrando para o escopo/tom do outro autor, sinalize antes de prosseguir.

## Referencial teórico (não negociável — já foi validado pelo orientador)

O projeto passou por um pivô teórico importante: a proposta inicial (QCA/quantitativa) foi rejeitada pelo orientador. **Não reintroduza QCA ou estatística descritiva como método autônomo.** O referencial atual é:

- **Base:** materialismo histórico-dialético
- **Método central:** método histórico-crítico de Maciel (2023) — a estatística descritiva em R segue válida, mas apenas como *momento empírico dentro do método dialético*, nunca como método autônomo ou conclusivo por si
- **Autores-chave:** Marx, Gramsci, Poulantzas, Offe, Jessop, Coutinho, Virgínia Fontes
- **Espinha dorsal do Capítulo 2:** tipologia de três polos de sustentabilidade social — **neoliberal**, **Welfare State**, **contra-hegemônica/Maciel**
- **Framework analítico:** três mediações — **econômica**, **política**, **ideológica** (substituem o antigo framework QCA de quatro categorias)

Qualquer trecho escrito deve deixar explícito em qual desses três polos um autor/argumento se posiciona, e como isso se relaciona com as três mediações. Dados quantitativos (municípios, IPS, ISS) devem estar subordinados a essa leitura, nunca apresentados como conclusão isolada.

## Regras de citação

- Padrão ABNT em todo o texto
- Toda citação (direta ou indireta com dado específico) precisa de página confirmada no PDF de origem — ver skill `citar-com-pagina`. Nunca aproxime ou "chute" um número de página.
- PDFs de referência ficam em `/literatura/`. Se uma fonte citada não estiver lá, ela precisa ser adicionada antes de ser usada — não cite de memória.
- Dados dos 52 municípios de Rondônia devem ser dados oficiais reais. Dados simulados já foram usados em fase exploratória anterior — **nunca apresente dado simulado como se fosse real na versão final.**

## Ferramentas do projeto

- **R**: pacote VIS Data 3 (dados Bolsa Família), pacote QCA de Dușa (uso descontinuado como método principal, mantido só como referência histórica do projeto)
- **Índices em discussão:** IPS (Índice de Progresso Social, Porter & Stern) como possível medida principal, com ISS (Índice de Sustentabilidade Social) como verificação auxiliar — estratégia de triangulação ainda não confirmada com o orientador
- **Pendência conhecida:** "Quadro Cintia" (tabela comparativa de concepções de Estado) — ainda não incorporado

## Estrutura de pastas

```
/literatura/     PDFs de artigos e livros (fonte de toda citação)
/capitulos/      drafts dos capítulos
/.claude/skills/ citar-com-pagina, revisar-texto
/.claude/agents/ buscador-artigos
```

## Como escrever comigo

Não escreva um capítulo inteiro de uma vez. Para cada trecho novo:
1. Proponha a estrutura/tópicos primeiro
2. Espere validação
3. Só então escreva, com citações já conferidas (`citar-com-pagina`)
4. Ofereça revisão (`revisar-texto`) antes de considerar o trecho fechado

Não presuma respostas a perguntas não respondidas — pergunte, mas siga a conversa com uma proposta concreta em vez de só levantar dúvidas.
