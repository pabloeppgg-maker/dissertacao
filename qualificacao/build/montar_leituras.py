"""Monta qualificacao/leituras/: uma pasta por dia do roteiro de estudo, com os
capítulos em .docx (pandoc a partir dos .md), os PDFs do acervo que o dia pede,
os gráficos usados nos slides e um LEIA-ME por dia (trecho do roteiro + itens
dos pontos de risco). Pasta derivada, fora do git. Rodar da raiz do projeto:

    python qualificacao/build/montar_leituras.py
"""
import os, re, shutil, subprocess, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(RAIZ)
Q = os.path.join(RAIZ, "qualificacao")
OUT = os.path.join(Q, "leituras")
LIT = os.path.join(RAIZ, "literatura")
CIT = os.path.join(LIT, "artigos citados")
NCIT = os.path.join(LIT, "artigos não citados")
REF = os.path.join(RAIZ, "abnt-reference.docx")
CAP = os.path.join(RAIZ, "capitulos")

if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)


def pandoc(src_md, dst_docx, resource_path=None, toc=False):
    cmd = ["pandoc", src_md, "-o", dst_docx, "--from", "gfm", "--to", "docx",
           f"--reference-doc={REF}", "-M", "lang=pt-BR"]
    if toc:
        cmd += ["--toc", "--toc-depth=2", "-M", "toc-title=Sumário"]
    if resource_path:
        cmd += [f"--resource-path={resource_path}"]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        print("  ! pandoc:", r.stderr.strip()[:300])


def capitulo(nome_md, destino, rotulo):
    pandoc(os.path.join(CAP, nome_md), os.path.join(destino, rotulo + ".docx"), resource_path=CAP)


def pdf(subpasta, nome, destino, rotulo):
    src = os.path.join(CIT if subpasta != "nao" else NCIT, subpasta if subpasta != "nao" else "", nome)
    if not os.path.exists(src):
        print("  ! PDF não encontrado:", nome)
        return
    shutil.copy2(src, os.path.join(destino, rotulo + ".pdf"))


def copiar(src, destino, rotulo=None):
    src = os.path.join(RAIZ, src)
    if not os.path.exists(src):
        print("  ! não encontrado:", src)
        return
    shutil.copy2(src, os.path.join(destino, rotulo or os.path.basename(src)))


# --- trechos do roteiro e dos pontos de risco -------------------------------
roteiro = open(os.path.join(Q, "roteiro-de-estudo.md"), encoding="utf-8").read()
riscos = open(os.path.join(Q, "pontos-de-risco-banca.md"), encoding="utf-8").read()

def secao_roteiro(marca):
    """Devolve o bloco '## Dia N' (ou '## No dia') até o próximo '## '."""
    m = re.search(r"^## " + re.escape(marca) + r".*?(?=^## |\Z)", roteiro, re.S | re.M)
    return m.group(0).strip() if m else ""

def itens_risco(numeros):
    blocos = []
    for n in numeros:
        m = re.search(r"^### " + str(n) + r"\. .*?(?=^### |^## |^---|\Z)", riscos, re.S | re.M)
        if m:
            blocos.append(m.group(0).strip())
    return "\n\n".join(blocos)

def perfil_banca():
    m = re.search(r"^## Perfil da banca.*?(?=^\*\*Regra geral)", riscos, re.S | re.M)
    return m.group(0).strip() if m else ""

def leiame(destino, titulo, trecho, riscos_txt, arquivos, extra=""):
    trecho = re.sub(r"^## [^\n]*\n", "", trecho, count=1)  # o título do dia já é o H1
    md = f"# {titulo}\n\n{trecho}\n\n"
    if extra:
        md += extra + "\n\n"
    if riscos_txt:
        md += "---\n\n# Pontos de risco a preparar neste dia\n\n" + riscos_txt + "\n\n"
    md += "---\n\n# Arquivos desta pasta\n\n" + "\n".join(f"- `{a}`" for a in sorted(arquivos)) + "\n"
    src = os.path.join(destino, "00 - LEIA-ME.md")
    open(src, "w", encoding="utf-8").write(md)
    pandoc(src, os.path.join(destino, "00 - LEIA-ME.docx"), toc=True)
    os.remove(src)

def listar(destino):
    return [f for f in os.listdir(destino) if not f.startswith("00 - LEIA-ME")]


# ============================================================================
# Dia 1
# ============================================================================
d = os.path.join(OUT, "Dia 1 - sex 18-09 - Esqueleto e banca"); os.makedirs(d)
print(os.path.basename(d))
capitulo("01-introducao.md", d, "01 - Cap 1 Introducao (ler inteiro)")
capitulo("05-percurso-metodologico.md", d, "02 - Cap 5 Percurso metodologico (ler os 3 primeiros paragrafos)")
copiar("qualificacao/pontos-de-risco-banca.docx", d, "03 - Pontos de risco e perfil da banca.docx")
BANCA = os.path.join(LIT, "banca-qualificacao")
def pdf_banca(nome, destino, rotulo):
    src = os.path.join(BANCA, nome)
    if not os.path.exists(src):
        print("  ! PDF não encontrado:", nome); return
    shutil.copy2(src, os.path.join(destino, rotulo + ".pdf"))
pdf_banca("Maciel, Jacomeli e Brasileiro - 2017 - Fundamentos da educacao integral politecnica da teoria a pratica.pdf", d, "04 - Maciel, Jacomeli e Brasileiro 2017 - Fundamentos da educacao integral politecnica (LER - orientador e suplente)")
pdf_banca("Piolli e Sala - 2019 - O Novotec e a implementacao da reforma do ensino medio na rede estadual paulista.pdf", d, "05 - Piolli e Sala 2019 - Novotec e reforma do EM paulista, interfaces com o PEI-SP (LER)")
pdf_banca("Dias - 2018 - Programa de Ensino Integral paulista problematizacoes sobre o trabalho docente.pdf", d, "06 - Dias 2018 - PEI paulista e trabalho docente (LER; nao e de Piolli, mas e o tema dele)")
pdf_banca("Piolli e Sala - 2022 - A reforma do ensino medio e as reformas empresariais na educacao.pdf", d, "07 - Piolli e Sala 2022 - Reforma do EM e reformas empresariais (se sobrar tempo)")
pdf_banca("Jacomeli, Barao e Goncalves - 2018 - A politica de educacao integral no Brasil e as diretrizes de Jomtien.pdf", d, "08 - Jacomeli, Barao e Goncalves 2018 - Educacao integral e Jomtien (se sobrar tempo)")
pdf_banca("Jacomeli, Barao e Goncalves - 2017 - Educacao integral do homem e a politica educacional brasileira.pdf", d, "09 - Jacomeli, Barao e Goncalves 2017 - Educacao integral do homem, limites e contradicoes (se sobrar tempo)")
links = """## Artigos da banca relacionados ao tema (baixados em 18/09/2026 para `literatura/banca-qualificacao/`, cópias nesta pasta)

- MACIEL, Antônio Carlos; JACOMELI, Mara Regina Martins; BRASILEIRO, Tânia Suely Azevedo. Fundamentos da educação integral politécnica: da teoria à prática. **Educação & Sociedade**, Campinas, v. 38, n. 139, p. 473-488, 2017. Coautoria do orientador com a suplente; fundamenta "educação integral politécnica", conceito da hipótese. **Não citado na dissertação: citar na versão final.**
- PIOLLI, Evaldo; SALA, Mauro. O Novotec e a implementação da Reforma do Ensino Médio na rede estadual paulista. **Crítica Educativa**, Sorocaba, v. 5, n. 1, p. 183-198, 2019. DOI 10.22476/revcted.v5i1.424. Interfaces do Novotec com as ETECs, o PEI-SP e o Inova Educação.
- PIOLLI, Evaldo; SALA, Mauro. A reforma do ensino médio e as reformas empresariais na educação. **EccoS**, São Paulo, n. 62, e23197, 2022. DOI 10.5585/eccos.n62.23197.
- DIAS, Viviane Cristina. Programa de Ensino Integral Paulista: problematizações sobre o trabalho docente. **Educação e Pesquisa**, São Paulo, v. 44, e180303, 2018. Autoria única (o levantamento inicial atribuíra a Piolli; corrigido no PDF). Crítica do trabalho docente no modelo ICE em SP.
- JACOMELI, Mara Regina Martins; BARÃO, Gilcilene de Oliveira Damasceno; GONÇALVES, Leandro Sartori. A política de educação integral no Brasil e suas relações com as diretrizes da conferência de Jomtien. **Revista Exitus**, Santarém, v. 8, n. 3, p. 32-57, 2018.
- JACOMELI, Mara Regina Martins; BARÃO, Gilcilene de Oliveira Damasceno; GONÇALVES, Leandro Sartori. Educação integral do homem e a política educacional brasileira: limites e contradições. **Revista HISTEDBR On-line**, Campinas, v. 17, n. 3, p. 842-860, 2017. DOI 10.20396/rho.v17i3.8651015.
- Lattes de Maria Berenice Alho da Costa Tourinho: buscar em https://buscatextual.cnpq.br/ (único perfil não levantado).
"""
leiame(d, "Dia 1 — sexta, 18/09: o esqueleto e a banca", secao_roteiro("Dia 1"),
       perfil_banca() + "\n\n" + itens_risco([7, 11]), listar(d), extra=links)

# ============================================================================
# Dia 2
# ============================================================================
d = os.path.join(OUT, "Dia 2 - sab 19-09 - Metodo"); os.makedirs(d)
print(os.path.basename(d))
capitulo("05-percurso-metodologico.md", d, "01 - Cap 5 Percurso metodologico (ler inteiro)")
capitulo("06-resultados.md", d, "02 - Cap 6 Resultados (ler so a secao 6.1)")
c5 = "cap5-percurso-metodologico"
pdf(c5, "Maciel - 2023 - O MÉTODO HISTÓRICO-CRÍTICO DE PRODUÇÃO ACADÊMICA Elementos didáticos para o trabalho pedagógic.pdf", d, "03 - Maciel 2023 - Metodo historico-critico (p. 19-23, 36-39)")
pdf(c5, "2022 - Introdução ao estudo do método de Marx.pdf", d, "04 - Netto 2011 - Introducao ao estudo do metodo de Marx (p. 22, 25, 55-57)")
pdf(c5, "844960381-Artigo-Frigotto-O-Enfoque-Da-Dialetica-Materialista-Historica-Na-Pesquisa-Educacional.pdf", d, "05 - Frigotto 2010 - Dialetica materialista historica na pesquisa educacional (p. 79-82)")
pdf(c5, "316785219-Educacao-e-Contradicao-Carlos-Jamil-Cury.pdf", d, "06 - Cury 2000 - Educacao e contradicao (p. 24; scan sem OCR)")
pdf(c5, "Guba et al. - s.d. - Competing Paradigms in Qualitative Research.pdf", d, "07 - Guba e Lincoln 1994 - Competing paradigms (p. 105)")
pdf(c5, "Zago - 2013 - O método dialético e a análise do real.pdf", d, "08 - Zago 2013 - Metodo dialetico e analise do real (p. 116)")
pdf("nao", "Aimportanciadosfundamentosontologicos.pdf", d, "09 - Masson 2014 - Importancia dos fundamentos ontologicos (p. 201)")
pdf("nao", "Anexo_C1_como_elaborar_projeto_de_pesquisa_-_antonio_carlos_gil.pdf", d, "10 - Gil - Como elaborar projeto de pesquisa (classificacao)")
pdf(c5, "Souza - 2006 - Políticas públicas uma revisão da literatura.pdf", d, "11 - Souza 2006 - Politicas publicas revisao da literatura (p. 24)")
pdf(c5, "Lima et al. - 2013 - Implementação de políticas públicas perspectivas analíticas.pdf", d, "12 - Lima e D'Ascenzi 2013 - Implementacao de politicas publicas (p. 104-106)")
leiame(d, "Dia 2 — sábado, 19/09: método (o dia mais importante)", secao_roteiro("Dia 2"),
       itens_risco([5, 6, 10]), listar(d))

# ============================================================================
# Dia 3
# ============================================================================
d = os.path.join(OUT, "Dia 3 - dom 20-09 - Resultados e numeros"); os.makedirs(d)
print(os.path.basename(d))
capitulo("06-resultados.md", d, "01 - Cap 6 Resultados (ler 6.2 a 6.4 e as notas das tabelas)")
copiar("APENDICES.md", d)  # tabela dos 52 municípios
pandoc(os.path.join(RAIZ, "APENDICES.md"), os.path.join(d, "02 - Apendice A - Tabela dos 52 municipios.docx"))
os.remove(os.path.join(d, "APENDICES.md"))
# cartão de números: da linha "### Cartão de números" até o fim do Dia 3
m = re.search(r"^### Cartão de números.*?(?=^## |\Z)", roteiro, re.S | re.M)
cart = m.group(0) if m else ""
open(os.path.join(d, "_cartao.md"), "w", encoding="utf-8").write("# Cartão de números para decorar\n\n" + cart.split("\n", 1)[1])
pandoc(os.path.join(d, "_cartao.md"), os.path.join(d, "03 - Cartao de numeros (decorar).docx"))
os.remove(os.path.join(d, "_cartao.md"))
c6 = "cap6-resultados"
pdf(c6, "Lowi - 1972 - Four systems of policy, politics, and choice.pdf", d, "04 - Lowi 1972 - Four systems of policy (p. 300, Table I)")
pdf(c6, "LC940 - COMPILADO.pdf", d, "05 - LC 940-2017 - Escola do Novo Tempo (vigente)")
pdf(c6, "LC1214 - COMPILADO.pdf", d, "06 - LC 1214-2023 - PEI (art. 1, 9, 19-22, 28, 33)")
pdf(c6, "717648192-Portaria-0045823947-SEI-0045955185-Portaria-1861-1.pdf", d, "07 - Portaria SEDUC 1861-2024 - componentes do modelo")
g = os.path.join(d, "08 - Graficos e figuras da secao 6"); os.makedirs(g)
for src, nome in [
    ("Dados pesquisa/graficos_bf/11_volume_anual_e_familias.png", "Grafico 1 - volume real e familias.png"),
    ("Dados pesquisa/graficos_bf/08_serie_consolidada_valor_medio.png", "Grafico 2 - valor medio real por fase.png"),
    ("Dados pesquisa/graficos_bf/09_indice_cobertura_e_valor.png", "Grafico 3 - decomposicao indexada.png"),
    ("Dados pesquisa/graficos_bf/12_concentracao_serie.png", "Grafico 4 - concentracao serie.png"),
    ("Dados pesquisa/graficos_bf/04_top10_municipios.png", "Grafico 5 - dez maiores municipios.png"),
    ("dispersao_integral_bf_ro.png", "Grafico 6 - dispersao BF x tempo integral.png"),
    ("Dados pesquisa/graficos_pei/composicao_gasto_pei_2019_2025.png", "Grafico 7 - composicao do investimento.png"),
    ("Dados pesquisa/graficos_pei/participacao_pei_seduc.png", "Grafico 8 - participacao no total SEDUC.png"),
    ("Dados pesquisa/graficos_pei/origem_fonte_pei.png", "Grafico 9 - origem da fonte.png"),
    ("Dados pesquisa/graficos_pei/saero_proficiencia_2023_2025.png", "Grafico 10 - SAERO proficiencia.png"),
    ("Dados pesquisa/graficos_pei/nuvem_historicos_educacao_integral.png", "Figura 1 - nuvem de palavras dos historicos.png"),
]:
    copiar(src, g, nome)
copiar("Dados pesquisa/empenhos_educacao_integral.xlsx", d, "09 - Planilha analitica dos empenhos (consulta, se perguntarem por uma nota).xlsx")
leiame(d, "Dia 3 — domingo, 20/09: os resultados e os números de bolso", secao_roteiro("Dia 3"),
       itens_risco([1, 2, 3, 12, 13]), listar(d))

# ============================================================================
# Dia 4
# ============================================================================
d = os.path.join(OUT, "Dia 4 - seg 21-09 - Referencial e as duas politicas"); os.makedirs(d)
print(os.path.basename(d))
capitulo("02-politicas-publicas-natureza-do-estado.md", d, "01 - Cap 2 Politicas publicas sob a natureza do Estado (Quadro 1, 2.1)")
capitulo("03-sustentabilidade-social.md", d, "02 - Cap 3 Sustentabilidade social (3.2 a 3.4)")
capitulo("04-bolsa-familia-educacao-integral.md", d, "03 - Cap 4 Bolsa Familia e educacao integral (4.1.3, 4.2.2 a 4.2.5, 4.3)")
c2, c3, c4 = "cap2-politicas-publicas-natureza-do-estado", "cap3-sustentabilidade-social", "cap4-bolsa-familia-educacao-integral"
pdf(c2, "TESE_CINTIAL.pdf", d, "04 - Silva 2023 (Cintia Adelia) - tese, base do Quadro 1 (p. 193)")
pdf(c2, "Dialnet-AIncansavelLutaDaEscolaPublicaContraODiaboAsPortas-4710549 (1).pdf", d, "05 - Maciel 2013 - A incansavel luta da escola publica (p. 74, duplo carater das desigualdades)")
pdf(c4, "Maciel et al. - 2024 - O Projeto Burareiro de Educacao Integral.pdf", d, "06 - Maciel et al 2024 - Projeto Burareiro (p. 1, 4, 15, 17)")
pdf(c4, "Carvalho - 2018 - Educacao integral no municipio de Ariquemes (PEI-RO).pdf", d, "07 - Carvalho 2018 - Educacao integral em Ariquemes (p. 14, 101, 133)")
pdf(c4, "Musiau - 2025 - Escola do Novo Tempo ensino integral em Rondonia PPP.pdf", d, "08 - Musiau 2025 - Escola do Novo Tempo e PPP (p. 53, 58, 81-82, 89-90, 100)")
pdf(c4, "Cavaliere - 2007 - Tempo de escola e qualidade na educacao publica.pdf", d, "09 - Cavaliere 2007 - Tempo de escola (quatro concepcoes)")
pdf(c4, "Cavaliere - 2010 - Anisio Teixeira e a educacao integral.pdf", d, "10 - Cavaliere 2010 - Anisio Teixeira (p. 256)")
pdf(c4, "Chagas - 2023 - CIEPs referencia de educacao integral e acoes neoliberais.pdf", d, "11 - Chagas 2023 - CIEPs")
pdf(c4, "Pacheco - 2011 - A politica educacional como espetaculo os CEUs de Sao Paulo.pdf", d, "12 - Pacheco 2011 - CEUs de Sao Paulo (p. 340)")
pdf(c4, "Guimaraes e Souza - 2018 - Educacao integral em tempo integral no Brasil licoes do passado.pdf", d, "13 - Guimaraes e Souza 2018 - Licoes do passado")
pdf(c4, "Moll - 2023 - Educacao integral e democracia campo em disputas.pdf", d, "14 - Barcelos e Moll 2023 - Educacao integral e democracia")
pdf(c4, "Saviani - 2007 - Trabalho e educacao fundamentos ontologicos e historicos.pdf", d, "15 - Saviani 2007 - Trabalho e educacao (politecnia)")
pdf(c4, "Nosella - 2007 - Trabalho e perspectivas de formacao dos trabalhadores.pdf", d, "16 - Nosella 2007 - Formacao dos trabalhadores")
pdf(c4, "Moura et al. - 2015 - Politecnia e formacao integrada.pdf", d, "17 - Moura, Lima Filho e Silva 2015 - Politecnia e formacao integrada")
pdf(c4, "Martins - 2021 - Gramsci educacao e escola unitaria.pdf", d, "18 - Martins 2021 - Gramsci, educacao e escola unitaria")
pdf_banca("Maciel, Jacomeli e Brasileiro - 2017 - Fundamentos da educacao integral politecnica da teoria a pratica.pdf", d, "17b - Maciel, Jacomeli e Brasileiro 2017 - Educacao integral politecnica (reler com 4.2.3)")
pdf(c4, "Monnerat et al. - 2007 - Do direito incondicional a condicionalidade do direito.pdf", d, "19 - Monnerat et al 2007 - Condicionalidade do direito (p. 1459-1460)")
pdf(c4, "Trovao e Dedecca - 2025 - O Bolsa Familia em uma decada de estagnacao.pdf", d, "20 - Trovao e Dedecca 2025 - Bolsa Familia numa decada de estagnacao")
pdf(c3, "Esping-Andersen - 1991 - As três economias políticas do welfare state.pdf", d, "21 - Esping-Andersen 1991 - Tres economias politicas do welfare state (desmercadorizacao)")
pdf(c3, "Kerstenetzky - 2016 - O Estado do Bem-Estar Social na Idade da Razão.pdf", d, "22 - Kerstenetzky 2016 - Estado do bem-estar social")
pdf(c2, "Jannuzzi - 2021 - Economia política e avaliação em políticas públicas no Brasil pós-2014.pdf", d, "23 - Jannuzzi 2021 - Economia politica e avaliacao (p. 104)")
pdf(c2, "5_543.+Artigo_Borja (3).pdf", d, "24 - Borja 2023 - hegemonia (transformismo, sem pagina)")
pdf(c2, "Mascaro - s.d. - Estado e forma política.pdf", d, "25 - Mascaro - Estado e forma politica")
TRANSF = os.path.join(LIT, "transformismo-gramsci")
for nome, rotulo in [
    ("Barbosa e Silva - 2024 - Modernizacao-restauradora e transformismo na politica do ensino medio pernambucano.pdf", "26 - Barbosa e Silva 2024 - Transformismo na educacao integral de Pernambuco, matriz ICE (p. 5, 12-15) LER"),
    ("Fresu - 2018 - O transformismo permanente Gramsci e a critica do fetichismo historico.pdf", "27 - Fresu 2018 - O transformismo permanente (pdf p. 6-7, 13)"),
    ("Silva - 2010 - O Risorgimento italiano no universo conceitual de Antonio Gramsci.pdf", "28 - Silva 2010 - Risorgimento e transformismo em Gramsci (pdf p. 4)"),
    ("LEIA-ME.docx", "29 - Transformismo - fontes, paginas e como citar em 6.4.2.docx"),
]:
    src = os.path.join(TRANSF, nome)
    if os.path.exists(src):
        shutil.copy2(src, os.path.join(d, rotulo + (".pdf" if nome.endswith(".pdf") else "")))
    else:
        print("  ! não encontrado:", nome)
leiame(d, "Dia 4 — segunda, 21/09: referencial teórico e as duas políticas", secao_roteiro("Dia 4"),
       itens_risco([4, 7, 8, 9]), listar(d))

# ============================================================================
# Dia 5
# ============================================================================
d = os.path.join(OUT, "Dia 5 - ter 22-09 - Ensaio geral"); os.makedirs(d)
print(os.path.basename(d))
copiar("qualificacao/apresentacao-qualificacao-2026-09-23.pptx", d, "01 - Apresentacao (ensaiar duas vezes, cronometrando).pptx")
copiar("qualificacao/apresentacao-estrutura.md", d, "02 - Estrutura da apresentacao com tempos.md")
copiar("qualificacao/pontos-de-risco-banca.docx", d, "03 - Pontos de risco (responder em voz alta aos itens 1 a 6).docx")
copiar("qualificacao/roteiro-de-estudo.docx", d, "04 - Roteiro completo.docx")
copiar("dissertacao_para_conferencia_2026-09-15-rev3.docx", d, "05 - Dissertacao rev3 (a versao que a banca tem).docx")
copiar("dissertacao_para_conferencia_2026-09-18.docx", d, "06 - Dissertacao 2026-09-18 (Tabela 5 e 6.2.2 refeitos; a banca NAO tem esta).docx")
leiame(d, "Dia 5 — terça, 22/09: ensaio geral e limites", secao_roteiro("Dia 5") + "\n\n" + secao_roteiro("No dia"),
       "", listar(d))

print("\nPronto:", OUT)
