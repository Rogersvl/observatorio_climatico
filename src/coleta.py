import requests
import json
from pathlib import Path
from constants import url, parameters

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


