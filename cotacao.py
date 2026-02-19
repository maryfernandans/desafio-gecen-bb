import requests
import pandas as pd
from datetime import datetime, timedelta

periodo_dias = 30
data_fim = datetime.today()
data_inicio = data_fim - timedelta(days=periodo_dias)

data_inicio_str = data_inicio.strftime("%d/%m/%Y")
data_fim_str = data_fim.strftime("%d/%m/%Y")


series = {
    "USD": 1,
    "EUR": 21619,
    "GBP": 21623,
    "JPY": 21621
}

def buscar_serie(codigo, moeda):
    url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados?formato=json&dataInicial={data_inicio_str}&dataFinal={data_fim_str}"
    response = requests.get(url)
    dados = response.json()
    
    df = pd.DataFrame(dados)
    df["Moeda"] = moeda
    df["data"] = pd.to_datetime(df["data"], dayfirts=True)
import requests
import pandas as pd
from datetime import datetime, timedelta


periodo_dias = 30
data_fim = datetime.today()
data_inicio = data_fim - timedelta(days=periodo_dias)

data_inicio_str = data_inicio.strftime("%d/%m/%Y")
data_fim_str = data_fim.strftime("%d/%m/%Y")


series = {
    "USD": 1,
    "EUR": 21619,
    "GBP": 21623,
    "JPY": 21621
}

def buscar_serie(codigo, moeda):
    url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados?formato=json&dataInicial=01/01/2025&dataFinal=31/01/2025"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            dados = response.json()
            df = pd.DataFrame(dados)
            df["Moeda"] = moeda
            df["data"] = pd.to_datetime(df["data"], dayfirst=True)
            df["valor"] = df["valor"].astype(float)
            return df[["data", "Moeda", "valor"]]
        else:
            return None
    except:
        return None

lista_dfs = []


for moeda, codigo in series.items():
    df_temp = buscar_serie(codigo, moeda)
    if df_temp is not None:
        lista_dfs.append(df_temp)


if lista_dfs:
    df_final = pd.concat(lista_dfs, ignore_index=True)
    df_final.to_csv('cotacoes_moedas.csv', index=False)
    print("Arquivo gerado com sucesso!")
else:
    print("Erro: Nenhum dado foi baixado.")