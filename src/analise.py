
import duckdb
from pathlib import Path


def analisar_dados():
    root = Path(__file__).resolve().parent.parent
    db_file = root / "database" / "observatorio.duckdb"

    connection = duckdb.connect(str(db_file), read_only=True)

    try:

        temperatura_maxima = connection.execute("""
            SELECT MAX(temperatura_maxima)
            FROM clima_diario
        """).fetchone()[0]

        temperatura_media = connection.execute("""
            SELECT ROUND(
                AVG((temperatura_minima + temperatura_maxima) / 2),
                2
            )
            FROM clima_diario
        """).fetchone()[0]

        precipitacao_total = connection.execute("""
            SELECT ROUND(SUM(precipitacao), 2)
            FROM clima_diario
        """).fetchone()[0]

        alternancia_precipitacao = connection.execute("""
            SELECT
                data,
                precipitacao
            FROM clima_diario
            WHERE precipitacao = (
                SELECT MAX(precipitacao)
                FROM clima_diario
            )
            OR precipitacao = (
                SELECT MIN(precipitacao)
                FROM clima_diario
            )
            ORDER BY data;
        """).df()

        precipitacao_semanal = connection.execute("""
            SELECT
                MIN(data) AS inicio,
                MAX(data) AS fim,
                ROUND(SUM(precipitacao), 2) AS precipitacao_acumulada
            FROM clima_diario
            WHERE data BETWEEN DATE '2026-10-01' AND DATE '2026-10-30'
            GROUP BY FLOOR((data - DATE '2026-10-01') / 7)
            ORDER BY inicio;
        """).df()

        print("\n===== OBSERVATÓRIO CLIMÁTICO LOCAL =====")

        print("\n1. Temperatura máxima do período:")
        print(f"{temperatura_maxima} °C")

        print("\n2. Temperatura média estimada do período:")
        print(f"{temperatura_media} °C")

        print("\n3. Precipitação acumulada:")
        print(f"{precipitacao_total} mm")

        # print("\n4. Dias com maior e menor precipitação:")
        # print(alternancia_precipitacao.to_string(index=False))

        print("\n5. Precipitação acumulada semanal:")
        print(precipitacao_semanal.to_string(index=False))

        print("\n===== HISTÓRICO DIÁRIO =====")

        historico = connection.execute("""
            SELECT
                data,
                temperatura_minima,
                temperatura_maxima,
                precipitacao
            FROM clima_diario
            ORDER BY data
        """).df()

        print(historico.to_string(index=False))

    finally:
        connection.close()


if __name__ == "__main__":
    analisar_dados()
