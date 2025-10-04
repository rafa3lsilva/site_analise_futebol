import pandas as pd
import requests
from datetime import date

URL_DADOS = "https://raw.githubusercontent.com/rafa3lsilva/webscrapping_redscore/refs/heads/main/jogos_do_dia/Jogos_do_Dia_RedScore_2025-10-03.csv"
URL_BASE_JOGOS = "https://raw.githubusercontent.com/rafa3lsilva/webscrapping_redscore/refs/heads/main/dados_redscore.csv"

def carregar_dados(data_escolhida: date):
    data_br = data_escolhida.strftime("%d/%m/%Y")
    data_iso = data_escolhida.strftime("%Y-%m-%d")

    df_historicos = pd.read_csv(URL_DADOS)

    url_jogos = f"{URL_BASE_JOGOS}/Jogos_do_Dia_RedScore_{data_iso}.csv"
    df_futuros = pd.DataFrame()

    try:
        df_futuros = pd.read_csv(url_jogos)
        if "hora" in df_futuros.columns:
            condicao_hora_valida = df_futuros["hora"].astype(str).str.match(r"^\d{2}:\d{2}$")
            df_futuros = df_futuros[condicao_hora_valida].copy()
            df_futuros["confronto"] = df_futuros["home"] + " x " + df_futuros["away"]
    except Exception as e:
        print(f"Erro ao carregar jogos: {e}")

    return df_historicos, df_futuros, data_br, data_iso
