"""
Séries históricas do hiato do produto (% do PIB potencial) do Banco Central, da IFI e do FGV IBRE.
Grava data/deck_pos_eleicao/hiato.json e docs_provisorio/Hiato do produto - BC, IFI e FGV IBRE.xlsx.

    python src/deck_pos_eleicao_hiato.py

Fontes:
- IFI: planilha "Estimativas do hiato do produto" (portal de dados da IFI; mediana dos métodos e intervalo
  de plausibilidade, Nota Técnica nº 61).
- FGV IBRE: planilha anexa ao post "Hiato do PIB se mantém positivo há 13 trimestres" (Considera e
  Bittencourt, função de produção). A PTF passou a ser tratada como tendência (filtro HP) a partir de 2023.
- BC: o RPM não traz a série em planilha. Ela é extraída dos vetores do Gráfico 2.2.8 ("Hiato do produto:
  estimativas e dispersão") do RPM de setembro de 2026 (cenário de referência e faixas mínimo-máximo e
  percentis 25-75). Escala calibrada pelos rótulos do eixo e pela linha do zero; a extração reproduz os
  valores citados no texto do RPM (0,5% no 2T26 e 0,4% no 3T26).
"""
import io
import json
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
import pymupdf
import requests

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "deck_pos_eleicao" / "hiato.json"
XLSX = ROOT / "docs_provisorio" / "Hiato do produto - BC, IFI e FGV IBRE.xlsx"
RPM = ROOT / "docs_provisorio" / "Relatórios" / "BCB - Relatório de Política Monetária.set.26.pdf"
IFI_URL = "https://www12.senado.leg.br/ifi/dados/arquivos/estimativas-do-hiato-do-produto-ifi.xlsx"
IBRE_URL = ("https://blogdoibre.fgv.br/sites/default/files/migracao-d7/"
            "copia_de_claudio-henrique_series_em_indices_e_bm_1t26pib_1.xlsx")
H = {"User-Agent": "Mozilla/5.0"}


def baixar(url):
    r = requests.get(url, timeout=120, headers=H)
    r.raise_for_status()
    return openpyxl.load_workbook(io.BytesIO(r.content), data_only=True).worksheets[0]


def ifi():
    ws = baixar(IFI_URL)
    out = {}
    for r in ws.iter_rows(min_row=3, values_only=True):
        if r[0] is None:
            continue
        k = f"{r[0].year}Q{(r[0].month - 1) // 3 + 1}"
        out[k] = {"hiato": round(r[2] * 100, 2), "lim_inf": round(r[1] * 100, 2), "lim_sup": round(r[3] * 100, 2)}
    return {"_fonte": f"IFI, planilha do hiato do produto ({ws.cell(1, 1).value}). {IFI_URL}", "trimestral": out}


def ibre():
    ws = baixar(IBRE_URL)
    out = {r[0]: round(r[8] * 100, 2) for r in ws.iter_rows(min_row=3, values_only=True) if r[0] and r[8] is not None}
    return {"_fonte": f"FGV IBRE (Considera e Bittencourt), função de produção. {IBRE_URL}", "trimestral": out}


def bcb():
    p = pymupdf.open(RPM)[83]  # página 84: Gráfico 2.2.8
    labs = sorted((float(w[4]), (w[1] + w[3]) / 2) for w in p.get_text("words")
                  if 300 < w[0] < 316 and 515 < w[1] < 606 and w[4].lstrip("-").isdigit())
    v, y = np.array([x[0] for x in labs]), np.array([x[1] for x in labs])
    a = np.polyfit(y, v, 1)[0]
    dr = p.get_drawings()
    zero_y = dr[15]["rect"].y0          # linha horizontal do zero
    val = lambda yy: a * (yy - zero_y)

    def pontos(g):
        res = []
        for it in g["items"]:
            for q in ((it[1], it[2]) if it[0] == "l" else (it[1], it[4]) if it[0] == "c" else ()):
                if not res or abs(res[-1].x - q.x) > 1e-6 or abs(res[-1].y - q.y) > 1e-6:
                    res.append(q)
        return res

    linha = pontos(dr[17])  # cenário de referência
    qs, ano, tri = [], 2003, 4
    for _ in linha:
        qs.append(f"{ano}Q{tri}")
        tri, ano = (1, ano + 1) if tri == 4 else (tri + 1, ano)
    out = {q: {"referencia": round(val(pt.y), 2)} for q, pt in zip(qs, linha)}
    for idx, nome in ((8, "max"), (9, "p75"), (10, "p25"), (11, "min")):  # áreas empilhadas: topo de cada faixa
        P = np.array([(pt.x, val(pt.y)) for pt in pontos(dr[idx])])
        for q, pt in zip(qs, linha):
            m = P[np.abs(P[:, 0] - pt.x) < 0.05]
            out[q][nome] = round(float(m[:, 1].max()), 2)
    assert abs(out["2026Q2"]["referencia"] - 0.5) < 0.05 and abs(out["2026Q3"]["referencia"] - 0.4) < 0.05
    return {"_fonte": "BCB, RPM de setembro de 2026, Gráfico 2.2.8 (extraído do PDF; cenário de referência e "
                      "dispersão de um conjunto de medidas de hiato).", "trimestral": out}


def main():
    dados = {"_coleta": pd.Timestamp.today().strftime("%Y-%m-%d"), "bcb": bcb(), "ifi": ifi(), "ibre": ibre()}
    OUT.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
    b, i, f = (dados[k]["trimestral"] for k in ("bcb", "ifi", "ibre"))
    qs = sorted(set(b) | set(i) | set(f))
    tab = pd.DataFrame({
        "Trimestre": qs,
        "BC - cenário de referência": [b.get(q, {}).get("referencia") for q in qs],
        "BC - mínimo": [b.get(q, {}).get("min") for q in qs],
        "BC - percentil 25": [b.get(q, {}).get("p25") for q in qs],
        "BC - percentil 75": [b.get(q, {}).get("p75") for q in qs],
        "BC - máximo": [b.get(q, {}).get("max") for q in qs],
        "IFI - hiato (mediana)": [i.get(q, {}).get("hiato") for q in qs],
        "IFI - limite inferior": [i.get(q, {}).get("lim_inf") for q in qs],
        "IFI - limite superior": [i.get(q, {}).get("lim_sup") for q in qs],
        "FGV IBRE - hiato": [f.get(q) for q in qs]})
    fontes = pd.DataFrame({"Fonte": ["BC", "IFI", "FGV IBRE"],
                           "Descrição": [dados[k]["_fonte"] for k in ("bcb", "ifi", "ibre")]})
    with pd.ExcelWriter(XLSX) as w:
        tab.to_excel(w, sheet_name="Hiato (% PIB potencial)", index=False)
        fontes.to_excel(w, sheet_name="Fontes", index=False)
    print("Gravado:", OUT, "e", XLSX)


if __name__ == "__main__":
    main()
