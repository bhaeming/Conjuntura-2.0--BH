"""
Coleta as séries do Painel Fiscal (BCB/SGS, Focus, IBGE/SIDRA, Tesouro/RTN e a tabela de taxas
implícitas do BC) e grava:

    data/fiscal/*.csv          uma tabela por fonte, para uso fora do painel
    painel_fiscal/dados.js     tudo junto, lido pelo painel_fiscal/index.html

    python src/painel_fiscal_dados.py
"""
import io
import json
import time
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

import openpyxl
import pandas as pd
import sidrapy
from bcb import sgs

ROOT = Path(__file__).resolve().parents[1]
OUT_CSV = ROOT / "data" / "fiscal"
OUT_JS = ROOT / "painel_fiscal" / "dados.js"
UA = {"User-Agent": "Mozilla/5.0 (painel-fiscal; Observatorio FIESC)"}

URL_TXIMPL = "https://www.bcb.gov.br/content/estatisticas/Documents/Tabelas_especiais/Tximplnp.xlsx"
RTN_PACOTE = "https://www.tesourotransparente.gov.br/ckan/api/3/action/package_show?id=resultado-do-tesouro-nacional"

# chave: (código SGS, início, nome, unidade). NFSP vem com sinal de necessidade (+ = déficit);
# o painel inverte para a convenção de resultado (+ = superávit).
SGS = {
    "primario_spc": (5793, "2002-01-01", "Resultado primário – setor público consolidado (12m)", "% PIB"),
    "nominal_spc": (5727, "2002-01-01", "Resultado nominal – setor público consolidado (12m)", "% PIB"),
    "juros_spc": (5760, "2002-01-01", "Juros nominais – setor público consolidado (12m)", "% PIB"),
    "primario_gc": (5783, "2002-01-01", "Resultado primário – Governo Federal e BC (12m)", "% PIB"),
    "primario_regionais": (5786, "2002-01-01", "Resultado primário – governos regionais (12m)", "% PIB"),
    "primario_estatais": (5789, "2002-01-01", "Resultado primário – empresas estatais (12m)", "% PIB"),
    "primario_gf_sem_inss": (7869, "2002-01-01", "Resultado primário – Governo Federal sem INSS (12m)", "% PIB"),
    "primario_inss": (7870, "2002-01-01", "Resultado primário – INSS (12m)", "% PIB"),
    "dbgg": (13762, "2006-12-01", "Dívida bruta do governo geral (DBGG)", "% PIB"),
    "dlsp": (4513, "2002-01-01", "Dívida líquida do setor público (DLSP)", "% PIB"),
    "dbgg_rs": (13761, "2006-12-01", "DBGG", "R$ milhões"),
    "dlsp_rs": (4478, "2002-01-01", "DLSP", "R$ milhões"),
    "selic_mes": (4189, "2002-01-01", "Selic acumulada no mês, anualizada", "% a.a."),
    "ipca_12m": (13522, "2002-01-01", "IPCA acumulado em 12 meses", "%"),
    "pib_12m_rs": (4382, "2001-01-01", "PIB acumulado em 12 meses, valores correntes", "R$ milhões"),
    "dpmfi_selic": (4177, "2002-01-01", "DPMFi indexada à Selic", "% do total"),
    "dpmfi_pre": (4178, "2002-01-01", "DPMFi prefixada", "% do total"),
    "dpmfi_cambio": (4173, "2002-01-01", "DPMFi indexada ao câmbio", "% do total"),
    "dpmfi_tr": (4174, "2002-01-01", "DPMFi indexada à TR", "% do total"),
    "dpmfi_igpm": (4175, "2002-01-01", "DPMFi indexada ao IGP-M", "% do total"),
    "dpmfi_igpdi": (4176, "2002-01-01", "DPMFi indexada ao IGP-DI", "% do total"),
    "dpmfi_tjlp": (4179, "2002-01-01", "DPMFi indexada à TJLP", "% do total"),
    "dpmfi_outros": (4180, "2002-01-01", "DPMFi – outros indexadores (inclui IPCA)", "% do total"),
    "dpmfi_prazo": (10618, "2006-01-01", "Prazo médio dos títulos emitidos", "meses"),
    "reservas": (3546, "2002-01-01", "Reservas internacionais", "US$ milhões"),
}


def baixar(url, tentativas=4, timeout=150):
    for i in range(tentativas):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
                return r.read()
        except Exception as exc:  # APIs públicas oscilam; tenta de novo
            print(f"  {url[:80]}: tentativa {i + 1} falhou ({exc})")
            time.sleep(5)
    raise RuntimeError(f"indisponível: {url}")


def get_sgs(code, start, tentativas=4):
    for i in range(tentativas):
        try:
            s = sgs.get({"v": code}, start=start)["v"]
            s.index = s.index.to_period("M").to_timestamp()
            return s.dropna().groupby(level=0).last()
        except Exception as exc:
            print(f"  SGS {code}: tentativa {i + 1} falhou ({exc})")
            time.sleep(5)
    raise RuntimeError(f"SGS {code} indisponível")


def odata(servico, params):
    url = (f"https://olinda.bcb.gov.br/olinda/servico/Expectativas/versao/v1/odata/{servico}?"
           + urllib.parse.urlencode({**params, "$format": "json"}, quote_via=urllib.parse.quote))
    return json.loads(baixar(url))["value"]


def get_focus_ipca12m():
    """Expectativa de IPCA 12 meses à frente (suavizada), média mensal das medianas diárias."""
    rows = odata("ExpectativasMercadoInflacao12Meses", {
        "$filter": "Indicador eq 'IPCA' and Suavizada eq 'S' and baseCalculo eq 0 and Data ge '2002-01-01'",
        "$select": "Data,Mediana", "$top": "20000"})
    s = pd.Series({pd.Timestamp(x["Data"]): x["Mediana"] for x in rows}).sort_index()
    return s.groupby(s.index.to_period("M").to_timestamp()).mean()


def get_focus_anual():
    ultima = odata("ExpectativasMercadoAnuais", {"$filter": "baseCalculo eq 0", "$orderby": "Data desc",
                                                 "$top": "1", "$select": "Data"})[0]["Data"]
    rows = odata("ExpectativasMercadoAnuais", {"$filter": f"Data eq '{ultima}' and baseCalculo eq 0",
                                               "$select": "Indicador,IndicadorDetalhe,DataReferencia,Mediana",
                                               "$top": "2000"})
    quer = {"Dívida bruta do governo geral": "dbgg", "Dívida líquida do setor público": "dlsp",
            "Resultado primário": "primario", "Resultado nominal": "nominal", "Selic": "selic",
            "IPCA": "ipca", "PIB Total": "pib"}
    out = {}
    for x in rows:
        if x["Indicador"] in quer and not x["IndicadorDetalhe"]:
            out.setdefault(quer[x["Indicador"]], {})[int(x["DataReferencia"])] = round(x["Mediana"], 2)
    return ultima, out


def get_pib_real():
    """PIB real: taxa acumulada em quatro trimestres (CNT, tabela 5932, variável 6562)."""
    df = sidrapy.get_table(table_code="5932", territorial_level="1", ibge_territorial_code="all",
                           variable="6562", classifications={"11255": "90707"}, period="all")
    df.columns = df.iloc[0]
    df = df.iloc[1:]
    cod = df["Trimestre (Código)"]
    idx = pd.to_datetime(cod.str[:4] + "-" + (cod.str[4:].astype(int) * 3).astype(str) + "-01")
    return pd.Series(pd.to_numeric(df["Valor"], errors="coerce").values, index=idx).dropna()


def get_tximpl():
    """Taxa de juros implícita (acumulada em 12 meses) da DBGG e da DLSP, tabela especial do BC."""
    wb = openpyxl.load_workbook(io.BytesIO(baixar(URL_TXIMPL)), read_only=True, data_only=True)
    meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto",
             "Setembro", "Outubro", "Novembro", "Dezembro"]
    out = {}
    for aba, linha, chave in [("DBGG_12meses", "Dívida bruta total", "tx_impl_dbgg"),
                              ("DLSP_12meses", "Dívida líquida total", "tx_impl_dlsp")]:
        rows = list(wb[aba].iter_rows(values_only=True))
        anos = next(r for r in rows if r[0] == "Discriminação")
        ms = next(r for r in rows if any(c in meses for c in r if isinstance(c, str)))
        alvo = next(r for r in rows if isinstance(r[0], str) and r[0].strip().startswith(linha))
        ano, dados = None, {}
        for a, m, v in zip(anos[2:], ms[2:], alvo[2:]):
            ano = int(a) if a not in (None, "") else ano
            if m in meses and isinstance(v, (int, float)):
                dados[pd.Timestamp(ano, meses.index(m) + 1, 1)] = float(v)
        out[chave] = pd.Series(dados).sort_index()
    return out


RTN_LINHAS = {  # prefixo da linha nas abas do RTN -> chave
    "1. RECEITA TOTAL": "receita_total",
    "2. TRANSF. POR REPARTIÇÃO": "transferencias",
    "3. RECEITA LÍQUIDA": "receita_liquida",
    "4. DESPESA TOTAL": "despesa_total",
    "4.1  Benefícios Previdenciários": "previdencia",
    "4.2  Pessoal e Encargos": "pessoal",
    "4.3  Outras Despesas Obrigatórias": "outras_obrigatorias",
    "4.4  Despesas do Poder Executivo": "executivo_programacao",
    "8. RESULTADO PRIMÁRIO DO GOVERNO CENTRAL - AB": "primario",
    "9. JUROS NOMINAIS": "juros",
    "10. RESULTADO NOMINAL": "nominal",
}


def linhas_rtn(rows):
    achadas = {}
    for r in rows:
        rot = str(r[0]).strip() if r[0] is not None else ""
        for pref, chave in RTN_LINHAS.items():
            if chave not in achadas and rot.startswith(pref):
                achadas[chave] = r
    return achadas


def get_rtn(pib12):
    """Governo Central (RTN): anual em % do PIB e o acumulado em 12 meses até o último mês."""
    pac = json.loads(baixar(RTN_PACOTE))["result"]
    url = next(r["url"] for r in pac["resources"] if r.get("format") == "XLSX" and "Mensal" in r.get("name", ""))
    wb = openpyxl.load_workbook(io.BytesIO(baixar(url)), read_only=True, data_only=True)

    rows = list(wb["2.1-A"].iter_rows(values_only=True))
    cab = next(r for r in rows if r[0] == "Discriminação")
    anos = [int(a) for a in cab[1:] if isinstance(a, (int, float))]
    anual = {k: [round(100 * r[1 + i], 2) if isinstance(r[1 + i], (int, float)) else None for i in range(len(anos))]
             for k, r in linhas_rtn(rows).items()}

    rows = list(wb["1.1"].iter_rows(values_only=True))
    cab = next(r for r in rows if r[0] == "Discriminação")
    datas = [(j, pd.Timestamp(c).to_period("M").to_timestamp()) for j, c in enumerate(cab)
             if hasattr(c, "year")]
    ult_j, ult = datas[-1]
    js = [j for j, d in datas[-12:]]
    m12 = {k: round(100 * sum(r[j] or 0 for j in js) / pib12[ult], 2) for k, r in linhas_rtn(rows).items()}
    return {"anos": anos, "series": anual, "acum12": {"ate": ult.strftime("%Y-%m"), "valores": m12}}, url


def main():
    OUT_CSV.mkdir(parents=True, exist_ok=True)
    OUT_JS.parent.mkdir(parents=True, exist_ok=True)

    print("SGS…")
    mensal = {k: get_sgs(c, ini) for k, (c, ini, _, _) in SGS.items()}
    print("Focus…")
    mensal["focus_ipca12m"] = get_focus_ipca12m()
    focus_data, focus = get_focus_anual()
    print("Taxas implícitas…")
    mensal.update(get_tximpl())
    print("SIDRA…")
    pib_real = get_pib_real()
    print("RTN…")
    rtn, rtn_url = get_rtn(mensal["pib_12m_rs"])

    # derivadas
    for k in ["primario_spc", "nominal_spc", "primario_gc", "primario_regionais", "primario_estatais",
              "primario_gf_sem_inss", "primario_inss"]:
        mensal[k] = -mensal[k]  # NFSP -> resultado (+ = superávit)
    # o SGS não tem a parcela atrelada ao IPCA; ela é o que falta para fechar 100%
    mensal["dpmfi_ipca"] = 100 - sum(mensal[k] for k in ["dpmfi_selic", "dpmfi_pre", "dpmfi_cambio", "dpmfi_tr",
                                                        "dpmfi_igpm", "dpmfi_igpdi", "dpmfi_tjlp", "dpmfi_outros"])
    mensal["pib_nominal_var"] =(mensal["pib_12m_rs"] / mensal["pib_12m_rs"].shift(12) - 1) * 100
    mensal["pib_real_var"] = pib_real.reindex(pd.date_range(pib_real.index.min(), mensal["pib_12m_rs"].index.max(),
                                                            freq="MS")).ffill()
    mensal["selic_12m"] = ((1 + mensal["selic_mes"] / 100) ** (1 / 12)).rolling(12).apply(lambda x: x.prod()) * 100 - 100
    mensal["juro_real_exante"] = ((1 + mensal["selic_mes"] / 100) / (1 + mensal["focus_ipca12m"] / 100) - 1) * 100
    mensal["juro_real_expost"] = ((1 + mensal["selic_12m"] / 100) / (1 + mensal["ipca_12m"] / 100) - 1) * 100

    df = pd.DataFrame(mensal).sort_index()
    df = df[df.index >= "2002-01-01"]
    df.index.name = "data"
    df.round(4).to_csv(OUT_CSV / "series_mensais.csv", encoding="utf-8")
    pd.DataFrame(rtn["series"], index=rtn["anos"]).rename_axis("ano").to_csv(OUT_CSV / "rtn_governo_central_anual_pct_pib.csv")
    pd.DataFrame(focus).rename_axis("ano").to_csv(OUT_CSV / "focus_anual.csv")

    meta = {k: {"nome": n, "unidade": u, "fonte": f"BCB/SGS {c}"} for k, (c, _, n, u) in SGS.items()}
    meta.update({
        "focus_ipca12m": {"nome": "Expectativa de IPCA 12 meses à frente (Focus, suavizada)", "unidade": "%",
                          "fonte": "BCB/Focus"},
        "tx_impl_dbgg": {"nome": "Taxa implícita da DBGG (12m)", "unidade": "% a.a.", "fonte": "BCB, Tximplnp.xlsx"},
        "tx_impl_dlsp": {"nome": "Taxa implícita da DLSP (12m)", "unidade": "% a.a.", "fonte": "BCB, Tximplnp.xlsx"},
        "dpmfi_ipca": {"nome": "DPMFi indexada ao IPCA (resíduo dos demais indexadores)", "unidade": "% do total",
                       "fonte": "BCB/SGS 4173–4180 (cálculo)"},
        "pib_nominal_var": {"nome": "PIB nominal, variação em 12 meses", "unidade": "%", "fonte": "BCB/SGS 4382 (cálculo)"},
        "pib_real_var": {"nome": "PIB real, acumulado em 4 trimestres", "unidade": "%", "fonte": "IBGE/SIDRA 5932"},
        "selic_12m": {"nome": "Selic acumulada em 12 meses", "unidade": "%", "fonte": "BCB/SGS 4189 (cálculo)"},
        "juro_real_exante": {"nome": "Juro real ex-ante (Selic ÷ IPCA esperado 12m)", "unidade": "% a.a.",
                             "fonte": "BCB/SGS 4189 e Focus (cálculo)"},
        "juro_real_expost": {"nome": "Juro real ex-post (Selic 12m ÷ IPCA 12m)", "unidade": "%",
                             "fonte": "BCB/SGS 4189 e 13522 (cálculo)"},
    })
    for k in ["primario_spc", "nominal_spc", "primario_gc", "primario_regionais", "primario_estatais",
              "primario_gf_sem_inss", "primario_inss"]:
        meta[k]["nota"] = "sinal invertido em relação à NFSP: + = superávit"

    def lista(s):
        return [None if pd.isna(v) else round(float(v), 3) for v in s]

    saida = {
        "gerado_em": date.today().isoformat(),
        "mensal": {"datas": [d.strftime("%Y-%m") for d in df.index],
                   "series": {k: lista(df[k]) for k in df.columns}},
        "meta": meta,
        "rtn": rtn,
        "focus": {"data": focus_data, "series": {k: {str(a): v for a, v in sorted(d.items())} for k, d in focus.items()}},
        "fontes": {"tximpl": URL_TXIMPL, "rtn": rtn_url},
    }
    OUT_JS.write_text("// Gerado por src/painel_fiscal_dados.py. Não editar à mão.\nwindow.DADOS = "
                      + json.dumps(saida, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    ult = df.dropna(subset=["dbgg"]).index.max().strftime("%Y-%m")
    print(f"OK: {len(df)} meses (DBGG até {ult}); Focus de {focus_data}; RTN 12m até {rtn['acum12']['ate']}")


if __name__ == "__main__":
    main()
