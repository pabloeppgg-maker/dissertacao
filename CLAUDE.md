# CLAUDE.md — Dissertação PPGPP/UNIR

Este arquivo é carregado em toda sessão. Contém o que não pode ser esquecido ou reinterpretado a cada conversa. Não repita este conteúdo em prompts — ele já está disponível.

## Sobre o projeto

Dissertação de mestrado em Políticas Públicas (PPGPP/UNIR), de autoria exclusiva de João Pablo Claudino Lima.

**Título:** "Políticas Públicas e Sustentabilidade Social: Um Estudo Comparativo entre os Custos do Bolsa Família e o Investimento em Educação Integral no Estado de Rondônia."

**Comparação central:** Programa Bolsa Família (federal, transferência de renda) x Programa de Educação Integral — PEI (estadual, institucionalizado pela Lei Complementar nº 1.214/2023), aplicado nos 52 municípios de Rondônia.

**Autoria:** a obra é de autoria única de João Pablo Claudino Lima. Todos os capítulos são de sua responsabilidade — não há mais divisão de autoria nem co-autoria (atualizado em 14/07/2026; antes havia co-autoria com Abner, agora encerrada).

## Referencial teórico (não negociável — já foi validado pelo orientador)

O projeto passou por um pivô teórico importante: a proposta inicial (QCA/quantitativa) foi rejeitada pelo orientador. **Não reintroduza QCA ou estatística descritiva como método autônomo.** O referencial atual é:

- **Base:** materialismo histórico-dialético
- **Método central:** método histórico-crítico de Maciel (2023) — a estatística descritiva em R segue válida, mas apenas como *momento empírico dentro do método dialético*, nunca como método autônomo ou conclusivo por si
- **Autores-chave:** Marx, Gramsci, Poulantzas, Offe, Jessop, Coutinho, Virgínia Fontes
- **Espinha dorsal do Capítulo 2:** tipologia de três polos de sustentabilidade social — **neoliberal**, **Welfare State**, **contra-hegemônica/Maciel**
- **Framework analítico:** três mediações — **econômica**, **política**, **ideológica** (substituem o antigo framework QCA de quatro categorias)

Qualquer trecho escrito deve deixar explícito em qual desses três polos um autor/argumento se posiciona, e como isso se relaciona com as três mediações. Dados quantitativos (municípios, IPS, ISS) devem estar subordinados a essa leitura, nunca apresentados como conclusão isolada.

## Regras de citação

- Padrão ABNT em todo o texto. Citação no corpo pela NBR 10520:2023 (`(Sobrenome, ano, p. x)`); lista final pela NBR 6023:2018 com a Emenda 1:2025 — ver skill `referencias-abnt` e rodar `python .claude/skills/referencias-abnt/scripts/conferir_referencias.py` antes de gerar o .docx de entrega.
- Toda citação (direta ou indireta com dado específico) precisa de página confirmada no PDF de origem — ver skill `citar-com-pagina`. Nunca aproxime ou "chute" um número de página.
- PDFs de referência ficam em `/literatura/`. Se uma fonte citada não estiver lá, ela precisa ser adicionada antes de ser usada — não cite de memória.
- Dados dos 52 municípios de Rondônia devem ser dados oficiais reais. Dados simulados já foram usados em fase exploratória anterior — **nunca apresente dado simulado como se fosse real na versão final.**

## Ferramentas do projeto

- **R**: pacote VIS Data 3 (dados Bolsa Família), pacote QCA de Dușa (uso descontinuado como método principal, mantido só como referência histórica do projeto)
- **Índices em discussão:** IPS (Índice de Progresso Social, Porter & Stern) como possível medida principal, com ISS (Índice de Sustentabilidade Social) como verificação auxiliar — estratégia de triangulação ainda não confirmada com o orientador
- **"Quadro Cintia":** incorporado em 15/07/2026 como **Quadro 1** (Cap. 2, seção 2.1), adaptado aos três polos a partir de Silva (2023, p. 193 — Cintia Adélia da Silva é a "Silva (2023)" já citada no Cap. 2) e Maciel (2022).

## Estrutura de pastas

```
/literatura/     PDFs de artigos e livros (fonte de toda citação)
/capitulos/      drafts dos capítulos
/.claude/skills/ citar-com-pagina, revisar-texto, referencias-abnt (lista final: NBR 6023 + Emenda 2025; verificador em scripts/)
/.claude/agents/ buscador-artigos
```

## Versionamento (git e GitHub)

- Repositório git (branch `main`) com cópia no GitHub, em repositório **privado**: https://github.com/pabloeppgg-maker/dissertacao (`origin`, desde 29/10/2026). Depois de cada alteração pedida, fazer commit e `git push`.
- **Identidade dos commits:** `-c user.name="João Pablo Claudino Lima" -c user.email="pabloeppgg@gmail.com"` (não há `user.name` global neste PC). No PowerShell 5.1, passar a mensagem por arquivo (`-F`), porque aspas dentro de `-m` quebram o comando.
- **Push a partir do Claude Code:** o terminal não é interativo e o Git Credential Manager recusa o login. Antes do push, rodar `Remove-Item Env:GIT_TERMINAL_PROMPT -ErrorAction SilentlyContinue; $env:GCM_INTERACTIVE="always"`.
- **Não versionar:**
  - os PDFs de `literatura/`;
  - os CSVs de empenho de `Dados pesquisa/dados_empenho_seduc/`, que passam do limite de 100 MB do GitHub e foram tirados do histórico em 29/10/2026;
  - os dados de remuneração de `Dados pesquisa/remuneracao_seduc/`, que têm nomes e salários de servidores;
  - o áudio da qualificação.

  Versiona-se o texto, os scripts e os `.docx` de conferência. O `.gitignore` tem as regras.
- Qualquer arquivo novo acima de 100 MB é recusado pelo GitHub: deixar fora do git antes do commit, em vez de reescrever o histórico depois.

## Estilo de redação

- **Travessões com parcimônia.** Evite o uso excessivo de travessões (—) como recurso de aposto ou ênfase. Não use travessões como muleta para encaixar orações intercaladas; prefira reescrever a frase, ou usar vírgulas, parênteses ou dois-pontos. Como regra prática, evite mais de um par de travessões por parágrafo e nunca empilhe incisos entre travessões numa mesma frase. Reserve o travessão para os casos em que ele é de fato a melhor pontuação.
- **Parágrafos de tamanho controlado.** Não escreva parágrafos muito longos. Cada parágrafo deve sustentar uma ideia central; quando começar a acumular várias afirmações ou mediações distintas, quebre em parágrafos menores. Em regra, evite parágrafos que passem de ~8 linhas / uma frase que ocupe o parágrafo inteiro.
- **Citações diretas com o recuo correto (ABNT/NBR 10520):** citação direta com até 3 linhas fica no corpo do texto, entre aspas. Citação direta com **mais de 3 linhas** deve ser formatada como **citação longa** — em Markdown, use bloco de citação (`>`), que no `.docx` recebe recuo de 4 cm, fonte menor e espaço simples. Não deixe citação longa embutida no parágrafo entre aspas.

## Como escrever comigo

Não escreva um capítulo inteiro de uma vez. Para cada trecho novo:
1. Proponha a estrutura/tópicos primeiro
2. Espere validação
3. Só então escreva, com citações já conferidas (`citar-com-pagina`)
4. Ofereça revisão (`revisar-texto`) antes de considerar o trecho fechado

Não presuma respostas a perguntas não respondidas — pergunte, mas siga a conversa com uma proposta concreta em vez de só levantar dúvidas.
