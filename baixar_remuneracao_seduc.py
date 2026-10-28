"""Baixa a folha de remuneração de servidores da API pública da CGE/RO.

Fonte: https://transparencia.api.ro.gov.br/swagger/index.html
Endpoint: /api/v1/remuneracao-servidor (GET; Ano e Mes obrigatórios; PageSize 10-100)

Uso:
    python baixar_remuneracao_seduc.py 2024 1            # SEDUC, jan/2024
    python baixar_remuneracao_seduc.py 2024 1 --ug CGE   # outra unidade

Saídas em "Dados pesquisa/remuneracao_seduc/":
    remuneracao_<UG>_<ano>_<mes>.json  -> registros brutos (proventos/descontos discriminados)
    remuneracao_<UG>_<ano>_<mes>.csv   -> uma linha por servidor, com totais

Obs.: o WAF do Estado rejeita a consulta sem filtro de unidade na página 1;
por isso a busca sempre filtra por SiglaUg.
"""
import argparse, csv, json, sys, time
from pathlib import Path
import requests

BASE = "https://transparencia.api.ro.gov.br/api/v1/remuneracao-servidor"
HEADERS = {"User-Agent": "Mozilla/5.0", "Accept": "application/json"}
PASTA = Path(__file__).parent / "Dados pesquisa" / "remuneracao_seduc"


def get(params, tentativas=5):
    for t in range(tentativas):
        try:
            r = requests.get(BASE, params=params, headers=HEADERS, timeout=120)
            if "Request Rejected" in r.text:
                sys.exit(f"WAF rejeitou a URL: {r.url}")
            if r.status_code == 404:
                return None
            r.raise_for_status()
            return r.json()
        except (requests.RequestException, ValueError) as e:
            espera = 5 * (t + 1)
            print(f"  erro na pagina {params['Page']} ({e}); nova tentativa em {espera}s", file=sys.stderr)
            time.sleep(espera)
    sys.exit(f"desisti da pagina {params['Page']}")


def baixar(ano, mes, ug):
    params = {"Ano": ano, "Mes": mes, "SiglaUg": ug, "PageSize": 100, "Page": 1}
    registros = []
    while True:
        d = get(params)
        if d is None:
            break
        registros.extend(d["resultados"])
        if params["Page"] == 1 or params["Page"] % 10 == 0 or d["ultimaPagina"]:
            print(f"pagina {d['pagina']}/{d['totalDePaginas']} - {len(registros)}/{d['totalElementos']} registros", file=sys.stderr)
        if d["ultimaPagina"]:
            break
        params["Page"] += 1
        time.sleep(0.3)
    return registros


def achatar(s, ano, mes):
    bruto = sum(p["valor"] for p in s["proventos"])
    desc = sum(x["valor"] for x in s["descontos"])
    return {
        "ano": ano, "mes": mes,
        "nome": s["nome"], "lotacao": s["lotacao"], "cargo": s["cargo"],
        "situacao_funcional": s["situacaoFuncional"], "rotina": s["rotina"],
        "carga_semanal": s["cargaSemanal"],
        "data_admissao": s["dataAdmissao"], "data_desligamento": s["dataDesligamento"] or "",
        "data_inativo": s["dataInativo"] or "",
        "total_proventos": round(bruto, 2),
        "total_descontos": round(desc, 2),
        "liquido": round(bruto - desc, 2),
        "n_proventos": len(s["proventos"]), "n_descontos": len(s["descontos"]),
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("ano", type=int); ap.add_argument("mes", type=int)
    ap.add_argument("--ug", default="SEDUC")
    a = ap.parse_args()

    PASTA.mkdir(parents=True, exist_ok=True)
    base = PASTA / f"remuneracao_{a.ug}_{a.ano}_{a.mes:02d}"

    regs = baixar(a.ano, a.mes, a.ug)
    base.with_suffix(".json").write_text(json.dumps(regs, ensure_ascii=False), encoding="utf-8")

    linhas = [achatar(s, a.ano, a.mes) for s in regs]
    with open(base.with_suffix(".csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=linhas[0].keys()); w.writeheader(); w.writerows(linhas)

    print(f"{len(regs)} servidores salvos em {base}.json / .csv")
