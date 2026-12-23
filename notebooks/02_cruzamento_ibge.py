import requests
import pandas as pd

# População residente estimada (IBGE/SIDRA, agregado 6579, variável 9324)
codigos = [int(c) for c in df["Municipio_Ibge"]]
url = "https://servicodados.ibge.gov.br/api/v3/agregados/6579/periodos/-1/variaveis/9324"
resp = requests.get(
    url,
    params={"localidades": f"N6[{','.join(map(str, codigos))}]"},
    timeout=60,
)
resp.raise_for_status()

pop = {}
for serie in resp.json()[0]["resultados"][0]["series"]:
    ano, valor = next(iter(serie["serie"].items()))
    pop[int(serie["localidade"]["id"])] = int(valor)
print(f"Ano da estimativa: {ano} | municípios: {len(pop)}")

df["populacao"] = df["Municipio_Ibge"].astype(int).map(pop)
df["pct_moradores_que_pagaram_pix"] = df["QT_PES_PagadorPF"] / df["populacao"] * 100
df["pix_por_habitante"] = df["QT_PagadorPF"] / df["populacao"]
df["valor_por_habitante"] = df["VL_PagadorPF"] / df["populacao"]
df["ticket_medio"] = df["VL_PagadorPF"] / df["QT_PagadorPF"]

ranking = df.sort_values("pct_moradores_que_pagaram_pix", ascending=False)
display(ranking[[
    "Municipio", "populacao", "QT_PES_PagadorPF",
    "pct_moradores_que_pagaram_pix", "pix_por_habitante",
    "valor_por_habitante", "ticket_medio",
]])