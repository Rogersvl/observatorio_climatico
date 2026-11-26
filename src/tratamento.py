import pandas as pd
import json
from pathlib import Path



def tratar_dados():
    root = Path(__file__).resolve().parent.parent

    json_file = root / "data" / "raw" / "dados_originais.json"
    csv_file = root / "data" / "processed" / "dados_tratados.csv"
    with open(json_file, "r") as json_file:
        data = json.load(json_file)

    df = pd.DataFrame.from_dict(data["daily"])

    df = df.rename(columns={
        "time": "data",
        "temperature_2m_min": "temperatura_minima",
        "temperature_2m_max": "temperatura_maxima",
        "precipitation_sum": "precipitacao",

    })

    df["data"] = pd.to_datetime(df["data"], errors="coerce")
    colunas_numericas = [
        "temperatura_minima",
        "temperatura_maxima",
        "precipitacao",
    ]

    for coluna in colunas_numericas:
        df[coluna] = pd.to_numeric(df[coluna], errors="coerce")


    print("Qualidade de dados")


    print("\nTipos de dados: ")
    print(df.dtypes)

    print("\nValores ausentes: ")
    print(df.isnull().sum())

    print("quantidade de registros: ")
    print(len(df))

    print("\n Cobertura no período: ")
    print(df["data"].min(), df["data"].max())

    inconsistencias = df[
        (df["temperatura_minima"] > df["temperatura_maxima"]) |
        (df["precipitacao"] < 0)
    ]

    print("\n Registros inconsistencias: ")
    print(len(inconsistencias))



    #salvar
    csv_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(csv_file, index=False, encoding="utf-8")

    print(f"Dados tratados e salvos em: {csv_file}")

    return df



if __name__ == "__main__":
    tratar_dados()


