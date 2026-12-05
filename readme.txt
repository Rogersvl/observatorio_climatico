Observatório Climático Local

Objetivo geral

Coletar, tratar, armazenar e analisar dados meteorológicos históricos de Cuiabá–MT,
buscando identificar informações relevantes sobre temperaturas e precipitação que possam contribuir para a compreensão do comportamento climático local.

Informações do projeto

Localidade: Cuiabá–MT.

Coordenadas: -15.6014, -56.0979.

Período: 01/10/2026 a 30/10/2026.

Fonte: Open-Meteo.

Variáveis: temperatura mínima, temperatura máxima e precipitação diária.

Tecnologias utilizadas

Python

Requests

Pandas

DuckDB

SQL


observatorio_climatico/
│
├── data/
│   ├── raw/
│   │   └── dados_originais.json
│   │
│   └── processed/
│       └── dados_tratados.csv
│
├── database/
│   └── observatorio.duckdb
│
├── secrets/
│   └── .env
│
├── src/
│   ├── __init__.py
│   ├── analise.py
│   ├── armazenamento.py
│   ├── coleta.py
│   ├── config.py
│   ├── constants.py
│   └── tratamento.py
│
├── connect_database.py
├── dashboard.py
├── main.py
├── validacao.py
├── requirements.txt
├── .gitignore
└── readme.txt

Execução

Instale as dependências:

pip install -r requirements.txt

Execute os scripts na seguinte ordem:

python src/coleta.py
python src/tratamento.py
python src/armazenamento.py
python src/analise.py

Resultados

Indicadores calculados para o período:

Maior temperatura máxima: 39,5 °C.

Temperatura média diária estimada: 28,85 °C.

Precipitação acumulada: 83,80 mm.

Limitações

A análise contempla apenas 30 dias e utiliza dados históricos disponibilizados pela API Open-Meteo.
Os resultados não representam necessariamente medições diretas de uma estação meteorológica local nem previsões futuras.