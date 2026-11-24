# -*- coding: utf-8 -*-
"""Confere REFERENCIAS.md contra a NBR 6023:2018 (com a Emenda 1:2025) e contra
as citações dos capítulos (NBR 10520:2023).

O que verifica, nesta ordem:
  1. ORDEM   — lista em ordem alfabética pela entrada (autor/entidade/jurisdição)
               e, dentro da mesma entrada, por ano. Mesma entrada e mesmo ano
               exigem letra (2024a, 2024b), também nas citações.
  2. FORMA   — cada referência termina em ponto; meses abreviados como a norma
               pede (jan. fev. mar. abr. maio jun. jul. ago. set. out. nov. dez.);
               "Disponível em:" sempre com "Acesso em:"; entrada de entidade sem
               "SIGLA — NOME"; "In:", "et al." e "(org.)" na grafia da norma;
               um único trecho em negrito por entrada (o título, sem o subtítulo).
  3. CRUZAMENTO — toda citação (Autor, ano) dos capítulos tem referência, e toda
               referência é citada em algum capítulo. Em "X apud Y" conta só Y,
               a obra consultada, como manda a NBR 10520.

Limites: o cruzamento lê as formas (Autor, 2020), (Autor; Autor, 2020, p. 3),
Autor (2020), Autor e Autor (2020), Autor et al. (2020). Um par local/ano no
texto, como "(Salvador, 1950)", aparece como falso positivo em SEM REFERÊNCIA;
leis e decretos citados só pelo número, sem "(Brasil, 2023)", aparecem em NÃO
CITADA. Nos dois casos a decisão é do autor.

Uso:  python .claude/skills/referencias-abnt/scripts/conferir_referencias.py
      (roda da raiz do projeto; sai com código 1 se houver problema)
"""
import glob
import os
import re
import sys
import unicodedata

PROJ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
REFS = os.path.join(PROJ, "REFERENCIAS.md")
CAPS = sorted(glob.glob(os.path.join(PROJ, "capitulos", "0[1-9]-*.md"))) + \
       [os.path.join(PROJ, "APENDICES.md")]

ANO = r"(?:18|19|20)\d{2}[a-z]?"
MES_ERRADO = re.compile(r"\b(jan|fev|mar|abr|jun|jul|ago|set|out|nov|dez)\b(?!\.)|\bmai\.|\bmaio\.", re.I)
NOME = r"[A-ZÀ-Ú][A-Za-zÀ-ú'’-]+(?: (?:d[aeo]s?|von|van|de la|[A-ZÀ-Ú][A-Za-zÀ-ú'’-]+))*"


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def norm(s):
    return sem_acento(s).upper().strip()


# ------------------------------------------------------------------ referências

def ler_referencias():
    with open(REFS, encoding="utf-8") as f:
        texto = re.sub(r"<!--.*?-->", "", f.read(), flags=re.S)
    return [" ".join(b.split()) for b in re.split(r"\n\s*\n", texto)
            if b.strip() and not b.strip().startswith("#")]


def entrada(ref):
    """Autor(es), entidade ou jurisdição: o que vem antes do primeiro ponto
    seguido de espaço e maiúscula."""
    ref = ref.replace("**", "")          # o negrito do título não faz parte da entrada
    m = re.match(r"^(.*?)\.\s+(?=[A-ZÀ-Ú\[\d«“\"])", ref)
    return norm(m.group(1) if m else ref)


def sobrenome(ref):
    e = re.sub(r"\s*\(.*?\)\s*", "", entrada(ref).split(";")[0])
    return e.split(",")[0].strip()


def anos_da_ref(ref):
    """Anos candidatos de publicação, na ordem em que aparecem, ignorando o que
    vem depois de DOI/Disponível/Acesso (DOIs contêm sequências como 1590)."""
    corpo = re.split(r"\bDOI:|Dispon[ií]vel em|Acesso em", ref.replace("**", ""))[0]
    # intervalo no título, como "(2002-2015)", é recorte da obra, não ano de publicação
    corpo = re.sub(r"\(\d{4}\s*[-–]\s*\d{4}\)", "", corpo)
    return re.findall(rf"\b({ANO})\b", corpo)


# ------------------------------------------------------------------ citações

def citacoes_dos_capitulos():
    """{(nome como citado, ano): {arquivos}}. O nome é a string do primeiro
    autor tal como aparece no texto ('Amartya Sen', 'Lima Filho', 'Maciel')."""
    achadas = {}
    par_grupo = rf"({NOME}(?:; {NOME})*)(?: et al\.)?, ({ANO})"
    narrativa = rf"\b({NOME}(?:, {NOME})*(?: e {NOME})?)(?: et al\.)? \(({ANO}(?:[,;] {ANO})*)"
    for cap in CAPS:
        if not os.path.exists(cap):
            continue
        with open(cap, encoding="utf-8") as f:
            t = re.sub(r"<!--.*?-->", "", f.read(), flags=re.S)
        # legendas, textos alternativos de imagem e entradas em negrito trazem
        # pares local/ano ("Salvador, 1950") que não são citações
        t = re.sub(r"^(?:#+ .*|\*\*(?:Quadro|Tabela|Gráfico|Figura)\b.*)$", "", t, flags=re.M)
        t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
        t = re.sub(r"\*\*[^*\n]{0,120}\*\*", "", t)
        # a chave guarda TODOS os nomes da citação ("Barcelos e Moll", ou
        # "Na Ciência Política, Souza"): basta um deles casar com a lista
        for par in re.findall(rf"\(([^()]*?\b{ANO}\b[^()]*)\)", t):
            alvo = re.split(r"\bapud\b", par)[-1]
            for autores, ano in re.findall(par_grupo, alvo):
                nomes = tuple(a.strip() for a in autores.split(";"))
                achadas.setdefault((nomes, ano), set()).add(os.path.basename(cap))
        for autores, anos in re.findall(narrativa, t):
            nomes = tuple(a.strip() for a in re.split(r", | e ", autores))
            for ano in re.split(r"[,;] ", anos):
                achadas.setdefault((nomes, ano), set()).add(os.path.basename(cap))
    return achadas


def candidatos(nomes):
    """Sufixos de cada nome citado: ('Amartya Sen',) -> {'AMARTYA SEN', 'SEN'};
    ('Segundo Bedin',) -> {..., 'BEDIN'}; ('Lima Filho',) -> {'LIMA FILHO', 'FILHO'}."""
    saida = set()
    for nome in nomes:
        palavras = norm(nome).split()
        saida |= {" ".join(palavras[i:]) for i in range(len(palavras))}
    return saida


def main():
    problemas = []
    refs = ler_referencias()
    if not refs:
        sys.exit("REFERENCIAS.md vazio ou não encontrado.")

    citadas = citacoes_dos_capitulos()
    cit_por_sobrenome = {}
    for (nomes, ano), caps in citadas.items():
        for c in candidatos(nomes):
            cit_por_sobrenome.setdefault(c, set()).add(ano)

    # ano de cada referência: o candidato que é citado, se houver; senão o último
    info = []
    for r in refs:
        sob, anos = sobrenome(r), anos_da_ref(r)
        citados = cit_por_sobrenome.get(sob, set())
        # ano com letra (2023a) prevalece: um ano citado no título, como "revoga a Lei
        # nº 4.202, de 2017", não pode tomar o lugar do ano de publicação
        ano = (next((a for a in anos if a in citados and a[-1].isalpha()), None)
               or next((a for a in anos if a in citados), anos[-1] if anos else ""))
        info.append((entrada(r), ano, sob, r))

    # ---------------------------------------------------------------- ordem
    for (e1, a1, _, r1), (e2, a2, _, r2) in zip(info, info[1:]):
        if (e1, a1) > (e2, a2):
            problemas.append(("ORDEM", f"'{r2[:60]}…' deveria vir antes de '{r1[:60]}…'"))

    # ---------------------------------------------------------------- homônimos e duplicatas
    grupos = {}
    for e, a, sob, r in info:
        grupos.setdefault((sob, re.sub(r"[a-z]$", "", a)), []).append(a)
    for (sob, ano), letras in grupos.items():
        if len(letras) > 1 and any(not re.search(r"[a-z]$", a) for a in letras):
            problemas.append(("HOMÔNIMOS", f"{sob}, {ano}: {len(letras)} obras da mesma entrada e ano "
                                          f"precisam de letra (ex.: {ano}a, {ano}b), também nas citações"))
    for i, r in enumerate(refs):
        if r in refs[:i]:
            problemas.append(("DUPLICATA", r[:80]))

    # ---------------------------------------------------------------- forma
    for r in refs:
        cabeca = r[:80]
        if not r.endswith("."):
            problemas.append(("PONTO FINAL", cabeca))
        if "Disponível em:" in r and "Acesso em:" not in r:
            problemas.append(("ACESSO EM", "URL sem data de acesso: " + cabeca))
        if re.match(r"^[A-ZÀ-Ú]+ [—–-] [A-ZÀ-Ú ]+\.", r):
            problemas.append(("ENTIDADE", "entrada 'SIGLA — NOME' não é da norma; use só a sigla "
                                          "(IBGE.) ou só o nome por extenso: " + cabeca))
        if MES_ERRADO.search(r.split("Acesso em")[0]):
            problemas.append(("MÊS", "mês fora da abreviatura da norma (jan. fev. mar. abr. maio jun. "
                                     "jul. ago. set. out. nov. dez.): " + cabeca))
        if re.search(r"\bet\. al\b|\bet al\b(?!\.)", r):
            problemas.append(("ET AL.", "grafar 'et al.' com ponto: " + cabeca))
        if re.search(r"\bIn:", r) and " In: " not in r:
            problemas.append(("IN:", "grafar ' In: ' com espaço antes: " + cabeca))
        if re.search(r"\(orgs\.\)|\(Orgs?\.\)|\(coords?\.\)|\(Coords?\.\)", r):
            problemas.append(("ORG.", "a norma grafa '(org.)', '(coord.)', '(ed.)' em minúscula e no "
                                      "singular, mesmo com vários organizadores: " + cabeca))
        if re.search(r"[A-ZÀ-Ú]{2,}, [A-Z]\.[A-Z]\.", r):
            problemas.append(("INICIAIS", "iniciais separadas por espaço ('A. B.'): " + cabeca))
        if re.search(r"\bp\. ?\d+ [-–] \d+", r):
            problemas.append(("PÁGINAS", "intervalo sem espaços: 'p. 17-31': " + cabeca))
        if re.search(r"\bDOI: ?https?://", r):
            problemas.append(("DOI", "a norma grafa 'DOI: 10.xxxx/...' (sem https://doi.org/): " + cabeca))
        # destaque do título (NBR 6023, 8.2): um único trecho em negrito por
        # entrada; obra sem autor (entrada pelo título) não recebe destaque
        n_neg = r.count("**")
        sem_autor = re.match(r"^[A-ZÀ-Ú]+ [a-zà-ú]", r) is not None
        if n_neg == 0 and not sem_autor:
            problemas.append(("NEGRITO", "sem destaque do título (livro/tese: título; artigo: periódico; "
                                         "capítulo: livro; lei: diário; portaria/painel: título): " + cabeca))
        elif n_neg not in (0, 2):
            problemas.append(("NEGRITO", "mais de um trecho em negrito: " + cabeca))
        elif n_neg == 2 and re.search(r"\*\*[^*]*: [^*]*\*\*", r):
            problemas.append(("NEGRITO", "o subtítulo (após ': ') não recebe destaque: " + cabeca))

    # ---------------------------------------------------------------- cruzamento
    ref_por_sobrenome = {}
    for e, a, sob, r in info:
        ref_por_sobrenome.setdefault(sob, {}).setdefault(a, []).append(r)
        # entidade com nome composto ("RONDONIA. Secretaria...") também casa pela 1ª palavra
        ref_por_sobrenome.setdefault(sob.split()[0], {}).setdefault(a, []).append(r)

    for (nomes, ano), caps in sorted(citadas.items()):
        if not any(ano in ref_por_sobrenome.get(c, {}) for c in candidatos(nomes)):
            problemas.append(("SEM REFERÊNCIA", f"({'; '.join(nomes)}, {ano}) em {', '.join(sorted(caps))}: "
                                                 f"sem entrada correspondente (ou é local/ano, não citação)"))

    for e, a, sob, r in info:
        ok = any(a in cit_por_sobrenome.get(c, set()) for c in (sob, sob.split()[0]))
        if not ok:
            problemas.append(("NÃO CITADA", f"{r[:70]}… não é citada como ({sob.title()}, {a}) em capítulo algum"))

    # ---------------------------------------------------------------- saída
    print(f"REFERENCIAS.md: {len(refs)} entradas | citações distintas nos capítulos: {len(citadas)}")
    if not problemas:
        print("OK: nenhum problema encontrado.")
        return 0
    ordem = ["ORDEM", "HOMÔNIMOS", "DUPLICATA", "PONTO FINAL", "ACESSO EM", "ENTIDADE", "MÊS",
             "ET AL.", "IN:", "ORG.", "INICIAIS", "PÁGINAS", "DOI", "NEGRITO", "SEM REFERÊNCIA",
             "NÃO CITADA"]
    problemas.sort(key=lambda p: ordem.index(p[0]) if p[0] in ordem else 99)
    print(f"\n{len(problemas)} apontamento(s):\n")
    for tipo, msg in problemas:
        print(f"  [{tipo}] {msg}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
