
import duckdb
import pandas as pd
from pathlib import Path


def armazenar_dados():
    root = Path(__file__).resolve().parent.parent

    csv_file = root / "data" / "processed" / "dados_tratados.csv"
    db_file = root / "database" / "observatorio.duckdb"


    df = pd.read_csv(csv_file, parse_dates=["data"])


    db_file.parent.mkdir(parents=True, exist_ok=True)


    connection = duckdb.connect(str(db_file))

    try:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS clima_diario (
                data DATE PRIMARY KEY,
                temperatura_minima DOUBLE,
                temperatura_maxima DOUBLE,
                precipitacao DOUBLE
            )
        """)


        connection.execute("DELETE FROM clima_diario")


        connection.register("dados_df", df)


        connection.execute("""
            INSERT INTO clima_diario
            SELECT
                CAST(data AS DATE),
                temperatura_minima,
                temperatura_maxima,
                precipitacao
            FROM dados_df
        """)

        result = connection.execute("""
            SELECT COUNT(*) FROM clima_diario
        """).fetchone()

        print(f"Registros armazenados: {result[0]}")

        print("\nDados armazenados:")
        print(connection.execute("""
            SELECT * FROM clima_diario
            ORDER BY data
        """).df())

    finally:
        connection.close()


if __name__ == "__main__":
    armazenar_dados()
