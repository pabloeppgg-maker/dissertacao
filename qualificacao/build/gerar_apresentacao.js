// Gera qualificacao/apresentacao-qualificacao-2026-09-23.pptx
// Estrutura: qualificacao/apresentacao-estrutura.md (validada em 18/09/2026: 20 min, 18 slides).
// Rodar a partir de qualificacao/build:  node gerar_apresentacao.js
const pptxgen = require("pptxgenjs");
const path = require("path");

const RAIZ = path.resolve(__dirname, "..", "..");
const IMG = (p) => path.join(RAIZ, p);

// Paleta: azul dos gráficos do BF, verde para a educação integral, grafite para texto.
const C = {
  ink: "1F2937",      // texto
  muted: "6B7280",    // legendas
  bg: "FFFFFF",
  card: "F3F5F9",     // fundo de cartão
  dark: "1B2A41",     // fundo dos slides de abertura/fecho
  bf: "2E75D6",       // transferência de renda
  ei: "2E7D5B",       // educação integral
  warn: "B85042",     // limites / alertas
  line: "D1D5DB",
};
const FONT = "Arial";

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10 x 5.625
pres.author = "João Pablo Claudino Lima";
pres.title = "Qualificação — Políticas Públicas e Sustentabilidade Social (PPGPP/UNIR)";

const W = 10, H = 5.625, M = 0.5;
let n = 0;

// ---------- helpers ----------
function base(titulo, opts = {}) {
  const s = pres.addSlide();
  n += 1;
  s.background = { color: opts.dark ? C.dark : C.bg };
  if (titulo) {
    s.addText(titulo, {
      x: M, y: 0.3, w: W - 2 * M, h: 0.7, fontFace: FONT, fontSize: 26, bold: true,
      color: opts.dark ? "FFFFFF" : C.ink, isTextBox: true, margin: 0, valign: "middle",
    });
  }
  // rodapé
  s.addText(`Qualificação · PPGPP/UNIR · 23/09/2026`, {
    x: M, y: H - 0.4, w: 6, h: 0.25, fontFace: FONT, fontSize: 9,
    color: opts.dark ? "9CA3AF" : C.muted, isTextBox: true, margin: 0,
  });
  s.addText(String(n), {
    x: W - M - 0.6, y: H - 0.4, w: 0.6, h: 0.25, fontFace: FONT, fontSize: 9, align: "right",
    color: opts.dark ? "9CA3AF" : C.muted, isTextBox: true, margin: 0,
  });
  return s;
}

function card(s, x, y, w, h, fill = C.card) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill }, line: { color: fill }, rectRadius: 0.08 });
}

function txt(s, text, x, y, w, h, o = {}) {
  s.addText(text, Object.assign({
    x, y, w, h, fontFace: FONT, fontSize: 14, color: C.ink, isTextBox: true, margin: 0, valign: "top",
  }, o));
}

// lista com marcadores; items = strings ou {text, options}
function bullets(s, items, x, y, w, h, o = {}) {
  const arr = items.map((it, i) => {
    const t = typeof it === "string" ? { text: it } : it;
    return { text: t.text, options: Object.assign({ bullet: { indent: 12 }, breakLine: i < items.length - 1, paraSpaceAfter: 6 }, t.options || {}) };
  });
  s.addText(arr, Object.assign({
    x, y, w, h, fontFace: FONT, fontSize: 13, color: C.ink, isTextBox: true, margin: 0, valign: "top",
  }, o));
}

function stat(s, numero, rotulo, x, y, w, cor = C.bf, numSize = 30) {
  txt(s, numero, x, y, w, 0.55, { fontSize: numSize, bold: true, color: cor, valign: "bottom" });
  txt(s, rotulo, x, y + 0.58, w, 0.5, { fontSize: 10.5, color: C.muted });
}

function circulo(s, num, x, y, cor, d = 0.36) {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: cor }, line: { color: cor } });
  s.addText(String(num), { x, y, w: d, h: d, fontFace: FONT, fontSize: 12, bold: true, color: "FFFFFF", align: "center", valign: "middle", isTextBox: true, margin: 0 });
}

function tabela(s, rows, x, y, w, colW, o = {}) {
  const head = rows[0].map((c) => ({ text: c, options: { bold: true, color: "FFFFFF", fill: { color: o.headFill || C.ink }, fontSize: o.fontSize || 11, align: "center", valign: "middle" } }));
  const body = rows.slice(1).map((r, i) => r.map((c, j) => ({
    text: c, options: { fontSize: o.fontSize || 11, align: j === 0 ? "left" : "center", valign: "middle",
      fill: { color: i % 2 ? "FFFFFF" : C.card }, bold: !!(o.boldLast && i === rows.length - 2) },
  })));
  s.addTable([head, ...body], { x, y, w, colW, fontFace: FONT, color: C.ink, border: { type: "solid", pt: 0.5, color: C.line }, rowH: o.rowH || 0.3, margin: 0.04 });
}

function fonte(s, text, y = 4.85) {
  txt(s, text, M, y, W - 2 * M, 0.3, { fontSize: 9, color: C.muted, italic: true });
}

// ============================================================
// 1. Capa
// ============================================================
{
  const s = base(null);
  s.addImage({ path: IMG("imagens/logo-unir.png"), x: 0.6, y: 0.4, w: 2.8, h: 0.4 });
  s.addImage({ path: IMG("imagens/logo-ppgpp.png"), x: W - 0.6 - 1.7, y: 0.3, w: 1.7, h: 0.7 });
  txt(s, "FUNDAÇÃO UNIVERSIDADE FEDERAL DE RONDÔNIA\nPROGRAMA DE PÓS-GRADUAÇÃO EM POLÍTICAS PÚBLICAS · MESTRADO PROFISSIONAL", 0.6, 1.2, W - 1.2, 0.55, { fontSize: 10, color: C.muted, align: "center", bold: true });
  txt(s, "Políticas Públicas e Sustentabilidade Social", 0.6, 1.85, W - 1.2, 0.6, { fontSize: 28, bold: true, color: C.ink, align: "center" });
  txt(s, "Um estudo comparativo entre os custos do Bolsa Família e o investimento em Educação Integral no Estado de Rondônia", 0.9, 2.5, W - 1.8, 0.8, { fontSize: 15, color: C.ink, align: "center" });
  txt(s, "João Pablo Claudino Lima", 0.6, 3.5, W - 1.2, 0.4, { fontSize: 16, bold: true, align: "center", color: C.bf });
  txt(s, "Orientador: Prof. Dr. Antônio Carlos Maciel", 0.6, 3.9, W - 1.2, 0.3, { fontSize: 12, align: "center" });
  txt(s, "Banca: Prof. Dr. Tomás Daniel Menéndez Rodríguez (UNIR/PPGPP) · Prof. Dr. Evaldo Piolli (UNICAMP/PPGE)\nSuplentes: Profa. Dra. Maria Berenice Alho da Costa Tourinho (UNIR/PPGPP) · Profa. Dra. Mara Regina Martins Jacomeli (UNICAMP/PPGE)", 0.6, 4.25, W - 1.2, 0.6, { fontSize: 10, align: "center", color: C.muted });
  txt(s, "Exame de qualificação · Porto Velho, 23 de setembro de 2026", 0.6, 4.9, W - 1.2, 0.3, { fontSize: 11, align: "center", bold: true });
  s.addNotes("Cumprimentar a banca. Dizer o título e que se trata de exame de qualificação: o texto traz as seções 1 a 5 fechadas e a seção 6 com as mediações econômica, política e ideológica desenvolvidas; 6.2.3, 6.5 e a seção 7 estão indicadas e serão escritas após a banca, por orientação. Tempo: 20 minutos.");
}

// ============================================================
// 2. De onde parte a pesquisa
// ============================================================
{
  const s = base("De onde parte a pesquisa");
  card(s, M, 1.2, 4.35, 3.3);
  txt(s, "O debate corrente", M + 0.25, 1.35, 3.9, 0.35, { fontSize: 12, bold: true, color: C.muted });
  bullets(s, [
    "“O país não gasta pouco, gasta mal”: ausência de planejamento de médio e longo prazos e descontinuidade dos programas (Jannuzzi, 2021, p. 104).",
    "O argumento costuma ser fundamentado no registro da eficiência fiscal, como se a questão se resolvesse na relação entre despesa e resultado.",
  ], M + 0.25, 1.75, 3.9, 2.6);
  card(s, 5.15, 1.2, 4.35, 3.3, "E8F0FB");
  txt(s, "O deslocamento proposto", 5.4, 1.35, 3.9, 0.35, { fontSize: 12, bold: true, color: C.bf });
  bullets(s, [
    "Analisar políticas públicas é examinar o Estado em ação: quem ganha o quê, quando e como (Lasswell).",
    "A pergunta sobre o custo é inseparável da pergunta sobre o projeto de sociedade que cada escolha orçamentária materializa.",
    "Duas apostas políticas de gestão, e não duas técnicas: manter a vida (transferência de renda) ou transformar as condições de vida (educação integral).",
  ], 5.4, 1.75, 3.9, 2.6);
  s.addNotes("A pesquisa nasce de uma tensão: a literatura diz que o Brasil gasta mal, mas diz isso no registro fiscal. Deslocamos a pergunta: não qual política é mais barata, mas o que a distribuição dos recursos entre manutenção da vida e transformação da vida revela sobre o projeto de sociedade do Estado. Não são duas técnicas administrativas; são duas apostas políticas com horizontes temporais distintos.");
}

// ============================================================
// 3. Objeto e recorte
// ============================================================
{
  const s = base("Objeto e recorte: Rondônia, 2019–2025");
  // esquerda: BF
  card(s, M, 1.2, 4.35, 3.55);
  txt(s, "Política federal de transferência de renda", M + 0.25, 1.35, 3.9, 0.35, { fontSize: 13, bold: true, color: C.bf });
  bullets(s, [
    "Bolsa Família (Lei 10.836/2004) → Auxílio Brasil (nov/2021–fev/2023) → Bolsa Família recriado (Lei 14.601/2023).",
    "Uma só política em três fases: a mesma população transita entre os arranjos.",
    "Gestão descentralizada: a União financia, o município executa.",
  ], M + 0.25, 1.75, 3.9, 1.7);
  stat(s, "131 mil", "famílias atendidas por mês (2025), nos 52 municípios", M + 0.25, 3.5, 3.9, C.bf, 26);
  // direita: EI
  card(s, 5.15, 1.2, 4.35, 3.55);
  txt(s, "Política estadual de educação integral", 5.4, 1.35, 3.9, 0.35, { fontSize: 13, bold: true, color: C.ei });
  bullets(s, [
    "Programa Escola do Novo Tempo (LC 940/2017): Ensino Médio, vigente.",
    "Programa de Educação Integral (LC 1.214/2023): Anos Finais e Ensino Médio.",
    "Uma só gerência, um só orçamento: a unidade de análise é a política, não cada programa.",
  ], 5.4, 1.75, 3.9, 1.7);
  stat(s, "20 escolas · 5.407 alunos", "em 13 dos 52 municípios (GEI/SEDUC, 2026)", 5.4, 3.5, 3.9, C.ei, 22);
  s.addNotes("O recorte 2019–2025 acompanha as transformações institucionais das duas políticas. No lado federal, a sucessão BF → Auxílio Brasil → BF 2023 é tratada como uma única política em três fases. No lado estadual, o que a SEDUC chama de educação integral são dois programas que coexistem: o Novo Tempo de 2017, no Ensino Médio, e o PEI de 2023. Já anuncio: o orçamento não os separa, e por isso a unidade de análise é a política estadual, não o PEI isolado. Volto a isso no slide 13.");
}

// ============================================================
// 4. Problema e objetivos
// ============================================================
{
  const s = base("Problema e objetivos");
  // Retorno do orientador (22/09/2026): a pergunta passa a ser de sustentabilidade social
  // e ganha a segunda pergunta, sobre as condições de transição entre as duas políticas.
  card(s, M, 1.12, W - 2 * M, 1.12, "E8F0FB");
  bullets(s, [
    "Que programa oferece maior sustentabilidade social ao Estado de Rondônia, o Bolsa Família ou a Educação Integral?",
    "Quais as condições para uma transição do Bolsa Família para a Educação Integral?",
  ], M + 0.3, 1.24, W - 2 * M - 0.6, 0.92, { fontSize: 14.5, bold: true, color: C.bf, paraSpaceAfter: 4 });

  txt(s, "Objetivo geral", M, 2.38, 4.4, 0.26, { fontSize: 11.5, bold: true, color: C.muted });
  txt(s, "Analisar a eficácia da sustentabilidade social rondoniense por meio do confronto entre os custos operacionais do Bolsa Família e o investimento na educação integral.", M, 2.62, 4.4, 0.68, { fontSize: 10.5 });
  txt(s, "Objetivos específicos", M, 3.30, 4.4, 0.26, { fontSize: 11.5, bold: true, color: C.muted });
  bullets(s, [
    "Contextualizar as concepções de sustentabilidade social sob a perspectiva do Estado neoliberal, do Bem-Estar Social e contra-hegemônica.",
    "Comparar a trajetória orçamentária do Bolsa Família e da Educação Integral no Estado, sob a ótica dos modelos de análise de políticas públicas.",
    "Analisar os resultados da comparação em face das concepções de sustentabilidade social dos projetos de sociedade e de Estado.",
  ], M, 3.56, 4.4, 1.5, { fontSize: 10, paraSpaceAfter: 3 });

  card(s, 5.3, 2.35, 4.2, 2.72);
  txt(s, "O que “retorno social” não é, o que é e sua relação com a sustentabilidade social", 5.55, 2.45, 3.8, 0.46, { fontSize: 11, bold: true, color: C.warn });
  bullets(s, [
    "Não é taxa de retorno, medida de impacto causal, nem razão entre recurso aplicado e resultado.",
    "É conceito orientador da comparação: as formas pelas quais a ação estatal incide sobre as condições de reprodução da vida.",
    "Apreende-se pela articulação das três mediações (seção 5, delimitação após o problema).",
    "Perguntar qual política oferece maior retorno social equivale a perguntar qual forma de intervenção estatal abre possibilidades de sustentabilidade social, e não qual produz maior efeito por unidade monetária.",
  ], 5.55, 2.95, 3.8, 2.05, { fontSize: 10, paraSpaceAfter: 3 });
  s.addNotes("Ler as duas perguntas. A primeira foi reformulada: não pergunta por maior retorno, mas por maior sustentabilidade social; a segunda, acrescentada no retorno do orientador, desloca a comparação para as condições de uma transição entre as duas políticas. Os termos custo, benefício e eficácia são mantidos porque nomeiam o debate público realmente existente, mas são submetidos à crítica do referencial. Retorno social está delimitado na seção 5: não é uma taxa, não é impacto causal; é o conceito que orienta a comparação e só se deixa apreender pela articulação das três mediações — e é por essa via que ele se liga à sustentabilidade social. Antecipo aqui a pergunta que a banca fará: não comparo por equivalência, comparo prioridades materiais do Estado.");
}

// ============================================================
// 5. Hipótese
// ============================================================
{
  const s = base("Hipótese");
  card(s, M, 1.2, 4.35, 2.2, "E8F0FB");
  txt(s, "Bolsa Família", M + 0.25, 1.3, 3.9, 0.35, { fontSize: 13, bold: true, color: C.bf });
  txt(s, "Atua na mitigação imediata da pobreza extrema, garantindo o que se pode chamar de sustentabilidade de sobrevivência: manutenção das condições materiais e biológicas de existência no curto prazo.", M + 0.25, 1.7, 3.9, 1.6, { fontSize: 12.5 });
  card(s, 5.15, 1.2, 4.35, 2.2, "E9F4EE");
  txt(s, "Educação integral", 5.4, 1.3, 3.9, 0.35, { fontSize: 13, bold: true, color: C.ei });
  txt(s, "Apresenta-se como a política de maior potencial para gerar sustentabilidade social efetiva, pela apropriação do saber historicamente acumulado e pela formação omnilateral politécnica, nos médio e longo prazos.", 5.4, 1.7, 3.9, 1.6, { fontSize: 12.5 });

  txt(s, "Formulá-la assim não opõe as duas políticas como alternativas excludentes, nem supõe que a segunda dispense a primeira. Pergunta em que medida cada uma incide sobre a reprodução intergeracional das desigualdades, e o que a distribuição dos recursos entre elas revela sobre as prioridades efetivamente assumidas pelo Estado.", M, 3.6, W - 2 * M, 0.8, { fontSize: 12 });

  // tríade
  const y = 4.45, wBox = 2.75, gap = 0.375;
  ["Potencial teórico", "Política concretamente implementada", "Resultado causal demonstrado"].forEach((t, i) => {
    const x = M + i * (wBox + gap);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: wBox, h: 0.42, fill: { color: "FFFFFF" }, line: { color: C.warn, pt: 1 }, rectRadius: 0.06 });
    txt(s, t, x, y, wBox, 0.42, { fontSize: 11, bold: true, color: C.warn, align: "center", valign: "middle" });
    if (i < 2) txt(s, "≠", x + wBox, y, gap, 0.42, { fontSize: 16, bold: true, color: C.warn, align: "center", valign: "middle" });
  });
  s.addNotes("A hipótese fala em POTENCIAL. A pesquisa distingue três planos que não coincidem: o potencial teórico da educação integral, a política concretamente implementada em Rondônia e o resultado causal, que o método não pretende demonstrar. Essa distinção é o que permite, ao final, dizer que os dados não falseiam o potencial, mas mostram que a forma concreta assumida no Estado o deixa em larga medida por realizar.");
}

// ============================================================
// 6. Fundamento e método
// ============================================================
{
  const s = base("Fundamento e método");
  // Retorno do orientador (22/09/2026): a terceira coluna passa a ser "A investigação"
  // e ganha par na quarta coluna, "A exposição" — os dois momentos do método.
  const cols = [
    { t: "Fundamento", c: C.ink, w: 1.95, items: ["Materialismo histórico-dialético.", "A realidade é material, histórica e contraditória (Netto, 2011, p. 22).", "Conhecer é ir da aparência à essência: estrutura e dinâmica do objeto."] },
    { t: "Método", c: C.bf, w: 2.25, items: ["Método histórico-crítico de produção acadêmica (Maciel, 2023).", "Dois momentos: investigação (apoderar-se da matéria) e exposição (das determinações simples às complexas).", "Categorias não são dadas a priori; emergem da articulação entre referencial e fontes (Maciel, 2023, p. 19)."] },
    { t: "A investigação", c: C.ei, w: 2.55, items: ["Momento empírico do percurso dialético, não método autônomo (Maciel, 2023).", "“A quantidade é uma qualidade” (Frigotto, 2010, p. 82).", "Investigação bibliográfico-documental: técnica de fichamento e análise de fontes (Maciel, 2023).", "Investigação empírica: dados primários, por coleta direta nos órgãos executores; dados secundários, nos institutos de pesquisa.", "Tabulação: Boto-Tabulador."] },
    { t: "A exposição", c: C.warn, w: 1.80, items: ["Materialismo histórico-dialético (Netto, 2011).", "Estrutura dissertativa (Severino, 2013).", "Análise histórico-crítica (Maciel, 2023)."] },
  ];
  let xCol = M;
  cols.forEach((col, i) => {
    const w = col.w, x = xCol;
    xCol += w + 0.15;
    card(s, x, 1.15, w, 3.85);
    circulo(s, i + 1, x + 0.15, 1.30, col.c, 0.32);
    txt(s, col.t, x + 0.55, 1.30, w - 0.7, 0.32, { fontSize: 11.5, bold: true, color: col.c, valign: "middle" });
    bullets(s, col.items, x + 0.18, 1.75, w - 0.36, 3.1, { fontSize: 9.5, paraSpaceAfter: 4 });
  });
  s.addNotes("Situar a pesquisa no quarto paradigma de Guba e Lincoln: o MHD. O método histórico-crítico de Maciel organiza dois momentos, e o slide agora os expõe separadamente: a investigação (colunas 3) e a exposição (coluna 4). Na investigação: a técnica bibliográfico-documental e a investigação empírica, com dados primários coletados diretamente nos órgãos executores e dados secundários nos institutos de pesquisa; a tabulação é feita no Boto-Tabulador. Na exposição: o fundamento é o materialismo histórico-dialético (Netto, 2011), a estrutura dissertativa segue Severino (2013) e a análise é histórico-crítica (Maciel, 2023). Os dados orçamentários e indicadores são o momento empírico, e não concluem a análise. A diferença para uma pesquisa positivista não está nas técnicas de coleta, mas em como os dados são interpretados: como expressões materiais de relações sociais, não como variáveis de uma equação causal.");
}

// ============================================================
// 7. Quadro 1 — três polos
// ============================================================
{
  const s = base("Quadro 1 — Os três polos de concepção do Estado");
  const rows = [
    ["Dimensão", "Polo neoliberal", "Welfare State", "Contra-hegemônico"],
    ["Forma histórica do Estado (Silva, 2023)", "Estado neoliberal (mínimo)", "Estado liberal intervencionista / de bem-estar", "Estado ampliado (Gramsci); superação da forma burguesa"],
    ["Determinação econômica (mediação econômica)", "Consumo por determinação de demanda; capitalismo neoliberal", "Produção e consumo; capitalismo monopolista intervencionista", "Produção; primazia do trabalho como fundamento do valor"],
    ["Concepção de sustentabilidade social (mediação ideológica)", "Capital humano; autonomia individual; focalização", "Inclusão por direitos universais; desmercadorização", "Reprodução material, biológica e simbólica; emancipação"],
    ["Expoentes", "Hayek, Friedman (raiz liberal clássica)", "Marshall, Keynes", "Marx, Gramsci, Antunes, Mourão, Maciel"],
  ];
  tabela(s, rows, M, 1.15, W - 2 * M, [2.3, 2.2, 2.2, 2.3], { fontSize: 10.5, rowH: 0.55 });
  txt(s, "A pesquisa se posiciona no polo contra-hegemônico e é dele que examina os demais: não como perspectivas a ponderar, mas como projetos de sociedade historicamente situados.", M, 4.05, W - 2 * M, 0.55, { fontSize: 12, bold: true, color: C.ei });
  fonte(s, "Fonte: elaboração do autor com base em Silva (2023, p. 193) e Maciel (2022). Seção 2.1.", 4.65);
  s.addNotes("O Quadro 1 é a espinha dorsal teórica. Cada polo articula uma forma de Estado, uma determinação econômica e uma concepção de sustentabilidade social. O conceito de sustentabilidade social tem origem empírica no balanço do Projeto Burareiro (Maciel et al., 2024, p. 17) e é disputado pelos três polos: essa disputa é o objeto da seção 3. A pesquisa não é neutra: posiciona-se no polo contra-hegemônico. Se perguntarem sobre o Welfare State: tratado como projeto historicamente situado, horizonte normativo da CF/88, decisão em discussão com o orientador. Bresser-Pereira foi retirado deste slide; no texto será revisto como gerencialismo da reforma de 1995.");
}

// ============================================================
// 8. As três mediações
// ============================================================
{
  const s = base("Conceitos analíticos: as três mediações (seção 6.1)");
  const med = [
    { t: "Mediação econômica", c: C.bf, q: "Quanto o Estado efetivamente destina a cada política, e o que isso revela sobre suas prioridades materiais?", d: "Volume real (IPCA, dez/2025), regularidade, relação com beneficiários e distribuição territorial." },
    { t: "Mediação política", c: C.ink, q: "Que arranjos de poder se materializam em cada política, e quem participa de sua gestão?", d: "Estrutura formal, governança, condicionalidades e critérios de adesão, correlações de força." },
    { t: "Mediação ideológica", c: C.ei, q: "Qual concepção de sustentabilidade social cada política materializa, e que projeto de sociedade lhe é subjacente?", d: "Posição de cada política diante dos três polos do Quadro 1." },
  ];
  med.forEach((m, i) => {
    const w = 2.9, x = M + i * (w + 0.15);
    card(s, x, 1.2, w, 2.95);
    txt(s, m.t, x + 0.2, 1.32, w - 0.4, 0.35, { fontSize: 13, bold: true, color: m.c });
    txt(s, m.q, x + 0.2, 1.72, w - 0.4, 1.35, { fontSize: 12, italic: true });
    txt(s, m.d, x + 0.2, 3.1, w - 0.4, 0.95, { fontSize: 11, color: C.muted });
  });
  card(s, M, 4.3, W - 2 * M, 0.55, "FBEFEC");
  txt(s, "A comparação não opera por equivalência: transferência de renda com condicionalidades e ampliação de jornada com reorganização curricular não são alternativas excludentes. O que se compara é como cada uma se posiciona diante da reprodução intergeracional das desigualdades.", M + 0.2, 4.3, W - 2 * M - 0.4, 0.55, { fontSize: 10.5, color: C.warn, valign: "middle" });
  s.addNotes("As mediações não são molduras fixas, mas sínteses parciais da articulação entre referencial e fontes (Maciel, 2023, p. 19; Cury, 2000, p. 24; Netto, 2011, p. 55-57). Cada uma tem uma pergunta orientadora. A caixa de baixo antecipa a objeção da escala: não comparo por equivalência. Um bilhão contra sete milhões não é defeito da comparação: é o dado sobre as prioridades do Estado.");
}

// ============================================================
// 9. Fontes e tratamento
// ============================================================
{
  const s = base("Fontes e tratamento dos dados (seção 5.3)");
  const f = [
    { t: "Transferência de renda", c: C.bf, n: "13.156 observações", d: "VIS Data 3/SAGI-MDS (Bolsa Família) e base do Auxílio Brasil; 52 municípios, série mensal." },
    { t: "Educação integral", c: C.ei, n: "1,13 milhão de notas de empenho", d: "UG 160001 (SEDUC), Portal da Transparência/RO, 2019–2025; identificação pelo histórico das notas." },
    { t: "Indicadores educacionais", c: C.ink, n: "IDEB 2017–2023 · SAERO 2023–2025", d: "Resposta da Gerência de Educação Integral ao pedido de acesso à informação (11/09/2026)." },
  ];
  f.forEach((it, i) => {
    const w = 2.9, x = M + i * (w + 0.15);
    card(s, x, 1.15, w, 2.05);
    txt(s, it.t, x + 0.2, 1.25, w - 0.4, 0.3, { fontSize: 12, bold: true, color: it.c });
    txt(s, it.n, x + 0.2, 1.55, w - 0.4, 0.45, { fontSize: 15, bold: true, color: it.c });
    txt(s, it.d, x + 0.2, 2.05, w - 0.4, 1.1, { fontSize: 10.5, color: C.muted });
  });
  card(s, M, 3.35, 5.7, 1.45);
  txt(s, "Tratamento", M + 0.2, 3.42, 5.3, 0.3, { fontSize: 12, bold: true });
  bullets(s, [
    "Deflação pelo IPCA (IBGE), preços de dezembro de 2025, mês a mês; mesma base nas duas séries.",
    "Classificador do gasto validado por amostra estratificada de 260 registros: precisão 91,9% [IC95% 86,9–96,0]; furo medido 3,9%; 58 empenhos de capital revisados um a um.",
    "Distinção entre gasto específico do programa e repasse ordinário às escolas (96,3% de concordância por valor).",
  ], M + 0.2, 3.72, 5.3, 1.1, { fontSize: 10.5 });
  card(s, 6.4, 3.35, 3.1, 1.45, "FBEFEC");
  txt(s, "O que a pesquisa não faz", 6.6, 3.42, 2.8, 0.3, { fontSize: 12, bold: true, color: C.warn });
  txt(s, "Não aplica técnicas econométricas de avaliação de impacto nem atribui causalidade. Coerência epistemológica, não limitação técnica: o método opera com mediações, não com variáveis isoladas (Frigotto, 2010, p. 80).", 6.6, 3.72, 2.8, 1.05, { fontSize: 10.5, color: C.warn });
  s.addNotes("Três dados próprios. A série do BF vem do VIS Data e da base do Auxílio Brasil. A série da educação integral foi reconstruída a partir de 1,13 milhão de notas de empenho, porque a política não tem ação orçamentária própria em todo o período: a identificação é pelo histórico das notas e foi validada por amostra. Os indicadores vieram por LAI. Tudo na mesma moeda, reais de dezembro de 2025. E o que não faço: avaliação causal de impacto, por coerência com o método.");
}

// ============================================================
// 10. Trajetória das duas políticas — linha do tempo
// ============================================================
{
  const s = base("Trajetória das duas políticas (seção 4)");
  function linha(y, cor, rotulo, eventos) {
    txt(s, rotulo, M, y - 0.85, 6, 0.3, { fontSize: 12, bold: true, color: cor });
    s.addShape(pres.shapes.LINE, { x: M + 0.7, y, w: W - 2 * M - 1.4, h: 0, line: { color: cor, pt: 2 } });
    const step = (W - 2 * M - 1.4) / (eventos.length - 1);
    eventos.forEach((e, i) => {
      const cx = M + 0.7 + i * step;
      s.addShape(pres.shapes.OVAL, { x: cx - 0.09, y: y - 0.09, w: 0.18, h: 0.18, fill: { color: cor }, line: { color: "FFFFFF", pt: 1 } });
      txt(s, e.a, cx - 0.7, y - 0.4, 1.4, 0.28, { fontSize: 11, bold: true, color: cor, align: "center" });
      txt(s, e.t, cx - 0.72, y + 0.15, 1.44, 0.75, { fontSize: 9, align: "center", color: C.ink });
    });
  }
  linha(2.0, C.bf, "Política federal de transferência de renda", [
    { a: "2004", t: "Lei 10.836: criação do Bolsa Família" },
    { a: "2021", t: "Lei 14.284: Auxílio Brasil" },
    { a: "2022", t: "Piso de R$ 600 (jun–ago); inflexão real" },
    { a: "2023", t: "Lei 14.601: Bolsa Família recriado" },
    { a: "2024", t: "Decreto 12.064: Cadastro Único" },
  ]);
  linha(3.95, C.ei, "Política estadual de educação integral: dois trilhos", [
    { a: "2005", t: "Projeto Burareiro (Ariquemes): origem da “sustentabilidade social”" },
    { a: "2012", t: "Projeto Guaporé (EF), Lei 4.202/2017" },
    { a: "2016", t: "Reunião SEDUC · ICE · Sonho Grande: adesão ao modelo" },
    { a: "2017", t: "LC 940: Escola do Novo Tempo (EM), vigente" },
    { a: "2023", t: "LC 1.214: PEI (EF + EM); revoga o Guaporé; adesão ao ETI federal" },
    { a: "2024", t: "Portaria SEDUC 1.861: internaliza os componentes do modelo" },
  ]);
  s.addNotes("Dois trilhos. No federal, uma política em três fases. No estadual, o que importa: a LC 1.214/2023 revoga a lei do Projeto Guaporé (Ensino Fundamental), não a do Novo Tempo (Ensino Médio), que segue vigente. A adesão ao modelo Escola da Escolha (ICE) foi decidida em 2016, ANTES de qualquer lei estadual de educação integral (Musiau, 2025, p. 90). A institucionalização veio depois e não a desfez; a Portaria 1.861/2024 prescreve os componentes do modelo. A origem do conceito de sustentabilidade social está no Burareiro, seção 4.2.4.");
}

// ============================================================
// 11. Mediação econômica I — transferência de renda
// ============================================================
{
  const s = base("Mediação econômica I: o Bolsa Família (6.2.1)");
  const rows = [
    ["Ano", "Famílias/mês", "Valor real anual", "Média/família"],
    ["2019", "77.406", "R$ 202,8 mi", "R$ 218"],
    ["2022", "111.978", "R$ 607,6 mi", "R$ 452"],
    ["2023", "126.963", "R$ 1,147 bi", "R$ 753"],
    ["2024", "130.095", "R$ 1,144 bi", "R$ 733"],
    ["2025", "131.168", "R$ 1,079 bi", "R$ 686"],
  ];
  tabela(s, rows, M, 1.15, 4.2, [0.7, 1.15, 1.3, 1.05], { fontSize: 10.5, rowH: 0.29, headFill: C.bf });
  txt(s, "Tabela 1 (resumida). 2020 e 2021 sob a lacuna do Auxílio Emergencial, não captado por nenhuma base.", M, 3.15, 4.2, 0.4, { fontSize: 9, color: C.muted, italic: true });
  s.addImage({ path: IMG("Dados pesquisa/graficos_bf/08_serie_consolidada_valor_medio.png"), x: 4.9, y: 1.15, w: 4.6, h: 2.41 });
  txt(s, "Gráfico 2 — valor médio real por família, por fase institucional.", 4.9, 3.57, 4.6, 0.25, { fontSize: 9, color: C.muted, italic: true });
  stat(s, "R$ 218 → R$ 733", "valor médio real por família, 2019 → 2024 (R$ dez/2025)", M, 3.75, 3.1, C.bf, 22);
  stat(s, "jun–ago/2022", "a inflexão real ocorre no Auxílio Brasil (piso de R$ 600), não na recriação de 2023", 3.7, 3.75, 3.0, C.bf, 22);
  stat(s, "32,8% → 38,0%", "participação de Porto Velho no valor transferido; os 10 maiores, 63,3% → 70,9%", 6.8, 3.75, 2.7, C.bf, 22);
  s.addNotes("Tabela 1: cobertura cresce 69%, volume real quintuplica, valor médio mais que triplica. Gráfico 2: a inflexão é jun–ago/2022, ainda no Auxílio Brasil, com o piso de R$ 600 instituído por emenda constitucional às vésperas do pleito. Concentração territorial: Porto Velho passa de 32,8% para 38,0% do valor transferido (população ≈ 29% do Estado). A elevação incidiu sobre uma base já concentrada. Se perguntarem do R$ 61 de 2020: Auxílio Emergencial substituiu o BF para a maioria das famílias; limite assumido, não erro.");
}

// ============================================================
// 12. Mediação econômica II — educação integral
// ============================================================
{
  const s = base("Mediação econômica II: educação integral (6.2.2)");
  const rows = [
    ["Ano", "Gasto específico", "Repasse ordinário", "% SEDUC"],
    ["2019", "R$ 9,88 mi", "R$ 1,70 mi", "0,50%"],
    ["2022", "R$ 13,98 mi", "R$ 8,56 mi", "0,43%"],
    ["2023", "R$ 12,76 mi", "R$ 8,43 mi", "0,41%"],
    ["2024", "R$ 10,79 mi", "R$ 9,31 mi", "0,30%"],
    ["2025", "R$ 6,75 mi", "R$ 10,69 mi", "0,21%"],
  ];
  tabela(s, rows, M, 1.15, 4.2, [0.6, 1.3, 1.3, 1.0], { fontSize: 10.5, rowH: 0.29, headFill: C.ei });
  txt(s, "Tabela 4 (resumida). Gasto específico: o que só existe porque o programa existe. Custo identificável, não total: a folha (SEGEP) entra após a qualificação. Atualização de 18/09: a origem das fontes de 2021–2022 foi decidida pelas normas; a retirada federal começa em 2022.", M, 3.15, 4.2, 0.6, { fontSize: 9, color: C.muted, italic: true });
  s.addImage({ path: IMG("Dados pesquisa/graficos_pei/participacao_pei_seduc.png"), x: 5.0, y: 1.15, w: 4.5, h: 2.38 });
  txt(s, "Gráfico 8 — gasto específico / total empenhado pela SEDUC, com a marca da LC 1.214/2023.", 5.0, 3.55, 4.5, 0.25, { fontSize: 9, color: C.muted, italic: true });
  stat(s, "−47,1%", "retração real do gasto específico entre 2023 e 2025, nos dois exercícios seguintes à LC 1.214/2023", M, 3.75, 3.1, C.warn, 24);
  stat(s, "90,8% → 31,7%", "parcela federal (FNDE) do gasto específico, 2019 → 2025; série completa pela LDO 2019 e Portaria STN 710/2021 (a rev3 entregue traz 97,8% e coluna indeterminada)", 3.7, 3.75, 3.0, C.ei, 22);
  stat(s, "61,3%", "do total de 2025 é repasse ordinário: passa a superar o gasto próprio do programa", 6.8, 3.75, 2.7, C.ei, 24);
  s.addNotes("Patamar de R$ 9,9 a 14 milhões entre 2019 e 2023, máximo em 2022; queda a R$ 6,75 milhões em 2025. Participação no total da SEDUC cai de 0,50% para 0,21%. O custeio federal se retira: 97,8% em 2019, 31,7% em 2025. O repasse ordinário às escolas (PNAE, PROAFI, PEALE), que elas receberiam de qualquer modo, passa a superar o gasto próprio. Leitura: o programa se amplia em escolas enquanto o investimento próprio encolhe. Contra a objeção de artefato de classificação: a gratificação, 86–90% do gasto específico, continua nomeada nas notas até out/2025; o que caiu foi o número e o valor das notas (36 em 2024, 16 em 2025). ATUALIZAÇÃO (18/09, depois da entrega): a coluna sem detalhamento da Tabela 5 foi resolvida pela LDO 2019 (art. 5º, §§ 8º-9º) e pela Portaria STN 710/2021: 221/621 = FNDE, 118 e 1540 = FUNDEB. Federal 90,8% (2019) → 68,5 (2021) → 64,3 (2022) → 62,9 → 31,4 → 31,7%; a retirada começa em 2022, antes da LC 1.214. Se perguntarem pelo 97,8% ou pela coluna indeterminada, dizer que a versão final traz a série completa.");
}

// ============================================================
// 13. Dois programas, um orçamento
// ============================================================
{
  const s = base("Dois programas, um orçamento");
  const rows = [
    ["Vínculo (Tabela 3)", "Escolas", "Etapa"],
    ["Apenas PEI (2023)", "7", "Anos Finais (+ EM em 5)"],
    ["PEI e Novo Tempo", "5", "AF pelo PEI; EM pelo Novo Tempo"],
    ["Apenas Novo Tempo (2017)", "8", "Ensino Médio"],
    ["Total", "20", "5.407 estudantes · 13 municípios"],
  ];
  tabela(s, rows, M, 1.15, 4.4, [2.0, 0.7, 1.7], { fontSize: 10.5, rowH: 0.3, boldLast: true, headFill: C.ei });
  const rows7 = [
    ["Exercício", "Novo Tempo", "PEI explícito", "Sem programa"],
    ["2019", "94,3%", "0,0%", "4,6%"],
    ["2021", "96,6%", "0,0%", "3,3%"],
    ["2023", "65,4%", "0,7%", "33,9%"],
    ["2024", "90,0%", "1,5%", "8,5%"],
    ["2025", "86,1%", "0,9%", "12,8%"],
  ];
  tabela(s, rows7, 5.2, 1.15, 4.3, [1.0, 1.1, 1.1, 1.1], { fontSize: 10.5, rowH: 0.3, headFill: C.ei });
  txt(s, "Tabela 7 (resumida): gasto específico segundo o programa nomeado na nota de empenho.", 5.2, 3.12, 4.3, 0.3, { fontSize: 9, color: C.muted, italic: true });
  card(s, M, 3.5, W - 2 * M, 1.3);
  bullets(s, [
    "A GIEI criada pela LC 1.214/2023 (art. 19) não aparece em nenhum empenho de 2019 a 2025. O que a SEDUC empenha, mês a mês, é a “Gratificação do PENT”, até a competência de outubro de 2025.",
    "O orçamento não separa o que a norma separa: não é possível, com o dado publicado, apurar o investimento no programa de 2023 isoladamente.",
    "A lei de 2023 se apresenta como reorganização; na execução, é uma camada sobre um programa que não foi extinto. Essa distância entre arquitetura legal e materialidade da despesa é, ela própria, o dado.",
  ], M + 0.2, 3.58, W - 2 * M - 0.4, 1.18, { fontSize: 10.5 });
  s.addNotes("Este é o slide em que assumo antes que perguntem. A resposta da GEI mostrou que PENT e PEI coexistem: 20 escolas, 13 delas com Ensino Médio pelo Novo Tempo. A Tabela 7 mostra que a série mede predominantemente o programa de 2017; o PEI é nomeado em menos de 2% do valor em qualquer ano. Isso não é tropeço, é achado: a GIEI da lei nova nunca foi paga como tal. Reconheço que as seções 1 e 5 ainda nomeiam o PEI como a política única; a versão final harmoniza com a seção 6 e com o resumo.");
}

// ============================================================
// 14. Mediação política
// ============================================================
{
  const s = base("Mediação política: dois arranjos institucionais (6.3)");
  card(s, M, 1.15, 4.35, 3.65, "E8F0FB");
  txt(s, "Bolsa Família", M + 0.25, 1.25, 3.9, 0.35, { fontSize: 13, bold: true, color: C.bf });
  bullets(s, [
    "Quem financia não é quem executa: União financia, município cadastra, oferta serviços e monitora (IGD).",
    "Cadastro Único como tecnologia política: a focalização pela renda per capita é opção, não imposição técnica.",
    "Condicionalidades: do direito incondicional à condicionalidade do direito (Monnerat et al., 2007, p. 1460).",
    "A instabilidade do arranjo (BF → AB → BF) e o salto de 2022 expõem seu caráter político.",
    "Tipologia de Lowi (1972): redistributiva. Execução integralmente estatal.",
  ], M + 0.25, 1.65, 3.9, 3.1, { fontSize: 11 });
  card(s, 5.15, 1.15, 4.35, 3.65, "E9F4EE");
  txt(s, "Educação integral", 5.4, 1.25, 3.9, 0.35, { fontSize: 13, bold: true, color: C.ei });
  bullets(s, [
    "Adesão seletiva de escolas e docentes: 40h em uma única unidade (art. 9º); GIEI de R$ 900 (regência), não incorporável (arts. 19-22).",
    "Matriz concebida fora do aparelho estatal: adesão ao Modelo Escola da Escolha (ICE) em 2016; formação introdutória custeada em 2020 (R$ 97,8 mil).",
    "Depois de 2020, nenhum empenho nomeia o ICE: o modelo foi internalizado. A Portaria 1.861/2024 prescreve Projeto de Vida, Protagonismo, Eletivas, Estudo Orientado.",
    "Gratificação passou de fonte federal a estadual. Materialmente, uma política de remuneração docente por adesão.",
    "Lowi: distributiva e regulatória.",
  ], 5.4, 1.65, 3.9, 3.1, { fontSize: 11 });
  s.addNotes("Dois arranjos de natureza distinta. O BF combina financiamento centralizado, execução descentralizada, focalização como critério e condicionalidade como forma. A educação integral opera por adesão e incentivo seletivo ao docente, e sua concepção pedagógica veio de fora do Estado. O que a pesquisa documenta: presença do ente privado na implantação (2016, 2020); depois, o modelo deixou de precisar do seu formulador, foi transposto para a norma e é executado por servidores e custeado pelo tesouro. Uso 'arranjo institucional', não 'desenho'. Ponto a aprofundar após a banca: o trabalho docente nesse arranjo.");
}

// ============================================================
// 15. Mediação ideológica
// ============================================================
{
  const s = base("Mediação ideológica (6.4)");
  card(s, M, 1.15, 4.35, 1.75, "E8F0FB");
  txt(s, "Bolsa Família", M + 0.25, 1.22, 3.9, 0.3, { fontSize: 12.5, bold: true, color: C.bf });
  txt(s, "Neoliberal na forma (focalização, condicionalidade), redistributivo no efeito material (R$ 218 → R$ 733). Não alcança o polo contra-hegemônico: atua sobre a privação imediata, não sobre as determinações que reproduzem a pobreza. Sustentabilidade de sobrevivência.", M + 0.25, 1.52, 3.9, 1.35, { fontSize: 11 });
  card(s, M, 3.05, 4.35, 1.75, "E9F4EE");
  txt(s, "Educação integral", M + 0.25, 3.12, 3.9, 0.3, { fontSize: 12.5, bold: true, color: C.ei });
  txt(s, "Como ideia, filia-se ao polo contra-hegemônico (escola unitária, politecnia). Como programa, sua arquitetura formativa (Projeto de Vida, protagonismo) expressa racionalidade neoliberal. O conjunto das evidências permite interpretar: ideia contra-hegemônica reconfigurada por uma racionalidade neoliberal (transformismo).", M + 0.25, 3.42, 3.9, 1.35, { fontSize: 11 });

  card(s, 5.15, 1.15, 4.35, 3.65);
  txt(s, "Crítica imanente: o critério da própria lei", 5.4, 1.22, 3.9, 0.3, { fontSize: 12.5, bold: true });
  txt(s, "A LC 1.214/2023, art. 1º, declara como fim a “elevação dos índices de desempenho”. O que o programa realiza segundo o padrão que escolheu para si?", 5.4, 1.52, 3.9, 0.7, { fontSize: 10.5, italic: true, color: C.muted });
  stat(s, "4,56 → 4,97 → 4,88", "IDEB do EM, 9 escolas comparáveis, 2017 · 2019 · 2023; 5 das 9 recuam de 2019 a 2023 (Tabela 8)", 5.4, 2.2, 3.9, C.ink, 20);
  stat(s, "40% a 44%", "abaixo do básico em Matemática no EM, SAERO 2023–2025; Português sem acumulação (Tabela 9)", 5.4, 3.1, 3.9, C.ink, 20);
  stat(s, "acima da rede, nenhuma proficiente", "9º ano, 2025: 244,7 e 245,8 contra 234 da rede; nenhuma das 12 escolas alcança o padrão proficiente (Tabela 10)", 5.4, 4.0, 3.9, C.ink, 16);
  s.addNotes("O BF materializa uma concepção contraditória: neoliberal na forma, redistributivo no efeito; é sustentabilidade de sobrevivência, categoria analítica, não juízo de valor. A educação integral exige distinguir ideia e programa. Os indicadores entram como crítica imanente: a lei elege o desempenho como fim, então pergunto o que ela realiza pelo seu próprio critério. Afirmação estrita: no período, os índices não apresentaram elevação sustentada. Sem contrafactual, sem causalidade. Se criticarem o IDEB: concordo, é medida gerencial, e por isso entra como crítica da racionalidade gerencial, não como medida de formação.");
}

// ============================================================
// 16. Limites
// ============================================================
{
  const s = base("Limites do estudo (5.4 e notas das tabelas)");
  const lim = [
    ["Recorte territorial", "Rondônia; o caso explicita, não generaliza."],
    ["Custo identificável ≠ custo total", "A folha dos professores da rede integral não é separável; registros da SEGEP após a qualificação, como verificação independente."],
    ["Sem avaliação causal de impacto", "Coerência epistemológica; os indicadores não são atribuídos causalmente às políticas."],
    ["Lacunas do dado público", "Auxílio Emergencial (abr/2020–out/2021) fora das bases; IDEB 2021 não divulgado para 7 de 13 escolas. A fonte sem detalhamento de 2021–2022 foi resolvida após a entrega (LDO 2019; Portaria STN 710/2021)."],
    ["Indicadores sem contrafactual", "Escolas não sorteadas; composição da rede mudou; fatores territoriais e institucionais não controlados."],
    ["O orçamento não separa PENT e PEI", "A série mede a política estadual; o PEI isolado não é apurável com o dado publicado."],
  ];
  lim.forEach((l, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = M + col * 4.6, y = 1.15 + row * 1.13, w = 4.4;
    card(s, x, y, w, 1.03);
    circulo(s, i + 1, x + 0.15, y + 0.15, C.warn, 0.32);
    txt(s, l[0], x + 0.6, y + 0.12, w - 0.75, 0.32, { fontSize: 12, bold: true, valign: "middle" });
    txt(s, l[1], x + 0.6, y + 0.45, w - 0.75, 0.55, { fontSize: 10, color: C.muted });
  });
  txt(s, "Os limites definem o alcance dos resultados; não os invalidam.", M, 4.55, W - 2 * M, 0.3, { fontSize: 12, bold: true, color: C.warn });
  s.addNotes("Enunciar os limites antes da conclusão, para que nenhum pareça descoberta da banca. O mais importante é o segundo: a série da educação integral é o custo orçamentariamente identificável; a folha vem da SEGEP e permitirá aferir a parcela do gasto específico que é folha e confrontar a série por fonte independente. O quarto item (fonte sem detalhamento em 2021–2022) já foi superado depois da entrega, com a LDO 2019 e a Portaria STN 710/2021; dizer isso se cobrarem. Sétimo limite, se perguntarem sobre a correlação da seção 6.2.1: a proxy de tempo integral do Censo Escolar inclui toda matrícula integral, não só a política estadual; a correlação (−0,34) é exploratória.");
}

// ============================================================
// 17. O que falta e o cronograma
// ============================================================
{
  const s = base("O que falta e o cronograma pós-qualificação");
  const blocos = [
    { t: "A escrever", c: C.bf, items: ["6.2.3 Confronto entre as duas políticas: tabela comparativa, índice 2019 = 100, razão entre os dispêndios.", "6.5 Articulação das mediações: síntese dialética e retomada da hipótese.", "Seção 7 Considerações finais."] },
    { t: "Dados a incorporar", c: C.ei, items: ["Registros de pagamento da gratificação (SEGEP): parcela da folha no gasto específico; verificação da série por fonte independente.", "Refazer 6.2.2 e 6.2.3 com a folha incorporada."] },
    { t: "Decisões teóricas com o orientador", c: C.ink, items: ["Polo do Estado de bem-estar e o conceito de desmercadorização (3.3).", "Substituição do termo “desenho” por “arranjo/forma institucional”.", "Aprofundamento das mediações política e ideológica."] },
    { t: "Revisões de forma e atualizações já feitas", c: C.warn, items: ["Já na versão de 18/09: Tabela 5 e Gráfico 9 refeitos com a classificação das fontes pela LDO 2019 e pela Portaria STN 710/2021 (federal 90,8% → 31,7%; FUNDEB em coluna própria).", "Conferência de páginas da seção 3; Lasswell no original em todas as seções.", "Harmonizar seções 1 e 5 com a política de dois programas (seção 6); parecer da banca item a item."] },
  ];
  blocos.forEach((b, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = M + col * 4.6, y = 1.15 + row * 1.85, w = 4.4;
    card(s, x, y, w, 1.72);
    txt(s, b.t, x + 0.2, y + 0.1, w - 0.4, 0.3, { fontSize: 12, bold: true, color: b.c });
    bullets(s, b.items, x + 0.2, y + 0.42, w - 0.4, 1.25, { fontSize: 10 });
  });
  s.addNotes("Dizer prazos que consigo cumprir. Ordem: (1) parecer da banca; (2) folha SEGEP e refazer 6.2.2/6.2.3; (3) 6.2.3, 6.5 e seção 7; (4) decisões teóricas com o orientador; (5) conferência da seção 3 e uniformização de citações; (6) ficha catalográfica e depósito. Ajustar as datas na véspera com o orientador.");
}

// ============================================================
// 18. Resposta provisória
// ============================================================
{
  const s = base("Resposta provisória ao problema", { dark: true });
  txt(s, "Nos termos delimitados no percurso metodológico, os resultados preliminares permitem interpretar que:", M, 1.15, W - 2 * M, 0.4, { fontSize: 13, color: "CBD5E1", italic: true });
  const pts = [
    ["Nenhuma das duas políticas, em sua materialidade rondoniense, realiza o polo contra-hegemônico da sustentabilidade social."],
    ["O Bolsa Família assegura sustentabilidade de sobrevivência, em escala e de forma real, sob forma neoliberal e efeito redistributivo."],
    ["A educação integral, que carrega o potencial de sustentabilidade social efetiva, foi implementada sob um modelo de racionalidade mercantil e desfinanciada nos dois exercícios seguintes à sua institucionalização."],
    ["A distribuição dos recursos revela um Estado que prioriza a manutenção da vida e deixa por realizar a sua transformação."],
  ];
  pts.forEach((p, i) => {
    const y = 1.65 + i * 0.72;
    circulo(s, i + 1, M, y + 0.05, i === 3 ? C.warn : C.bf, 0.34);
    txt(s, p[0], M + 0.55, y, W - 2 * M - 0.55, 0.68, { fontSize: 13.5, color: "FFFFFF", valign: "middle", bold: i === 3 });
  });
  txt(s, "Obrigado. À disposição da banca.", M, 4.7, 6, 0.35, { fontSize: 14, bold: true, color: "FFFFFF" });
  txt(s, "João Pablo Claudino Lima · pabloeppgg@gmail.com", M, 5.02, 6, 0.25, { fontSize: 10, color: "9CA3AF" });
  s.addNotes("Fechar em grau hedged ('permitem interpretar'), como no resumo. Este é o conteúdo que a seção 7 desenvolverá. Agradecer e abrir para a banca. Anotar cada observação com o nome de quem a fez.");
}

const OUT = path.join(RAIZ, "qualificacao", "apresentacao-qualificacao-2026-09-23.pptx");
pres.writeFile({ fileName: OUT }).then((f) => console.log("Gerado:", f));
