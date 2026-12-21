import requests
import pandas as pd
from datetime import date

# Na base do BCB os nomes vêm em MAIÚSCULAS, com acento
MUNICIPIOS = [
    "AGUDOS", "AREALVA", "AVAÍ", "BALBINOS", "BAURU", "BOREBI",
    "CABRÁLIA PAULISTA", "DUARTINA", "IACANGA", "LENÇÓIS PAULISTA",
    "LUCIANÓPOLIS", "MACATUBA", "PAULISTÂNIA", "PEDERNEIRAS", "PIRAJUÍ",
    "PIRATININGA", "PRESIDENTE ALVES", "REGINÓPOLIS", "UBIRAJARA",
]

BASE = ("https://olinda.bcb.gov.br/olinda/servico/Pix_DadosAbertos"
        "/versao/v1/odata/TransacoesPixPorMunicipio(DataBase=@DataBase)")

def coletar_mes(anomes: str) -> pd.DataFrame:
    """Baixa o Brasil inteiro no mês e filtra os 19 municípios da região."""
    params = {"$format": "json", "@DataBase": f"'{anomes}'"}
    resp = requests.get(BASE, params=params, timeout=180)
    resp.raise_for_status()
    df = pd.DataFrame(resp.json().get("value", []))
    if df.empty:
        return df
    df = df[df["AnoMes"] == int(anomes)]
    return df[(df["Estado_Ibge"] == 35) & (df["Municipio"].isin(MUNICIPIOS))].copy()

# Tenta do mês fechado mais recente para trás, até achar dados
hoje = date.today()
ano, mes = hoje.year, hoje.month
df = pd.DataFrame()
for _ in range(6):
    mes -= 1
    if mes == 0:
        ano, mes = ano - 1, 12
    anomes = f"{ano}{mes:02d}"
    print(f"Tentando {anomes}...")
    df = coletar_mes(anomes)
    if not df.empty:
        print(f"OK: {len(df)} municípios em {anomes}")
        break

display(df.sort_values("QT_PagadorPF", ascending=False))