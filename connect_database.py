import duckdb
from pathlib import Path
data_dir = Path(__file__).resolve().parent
file = data_dir / 'database' / 'observatorio.duckdb'

def query_database(query: str= "SELECT * from clima_diario", params=None):
     with duckdb.connect(file) as connection:
        return connection.execute(query, params or []).df()
