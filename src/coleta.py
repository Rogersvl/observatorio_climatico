import requests
import json
from pathlib import Path

url = "https://archive-api.open-meteo.com/v1/archive"

parameters = {
    "latitude": -15.6014,
    "longitude": -56.0979,
    "start_date": "2026-10-01",
    "end_date": "2026-10-31",
    "daily": [
        "temperature_2m_min",
        "temperature_2m_max",
        "precipitation_sum",
    ],
    "timezone": "America/Cuiaba",
}



def coletar_dados():
    response = requests.get(url, params=parameters)
    response.raise_for_status()

    data = response.json()

    path = Path(__file__).resolve().parent.parent
    file = path / 'data' / 'raw' / 'dados_originais.json'

    file.parent.mkdir(parents=True, exist_ok=True)
    with open(file, 'w', encoding='utf-8') as json_file:
        json.dump(data, json_file, ensure_ascii=False, indent=4)

    print(f"Dados salvos em: {path}")

    print(data)
    return data


if __name__ == "__main__":
    dados = coletar_dados()
    print("Coleta concluída.")
    print(f"Quantidade de dias: {len(dados["daily"]["time"])}")


