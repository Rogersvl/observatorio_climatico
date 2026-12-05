
import duckdb
from pathlib import Path


def validar_dados():
    root = Path(__file__).resolve().parent
    db_file = root / "database" / "observatorio.duckdb"

    connection = duckdb.connect(str(db_file), read_only=True)

    try:

        # 1. Quantidade de registros
        quantidade_registros = connection.execute("""
            SELECT COUNT(*)
            FROM clima_diario
        """).fetchone()[0]

        # 2. Datas duplicadas
        datas_duplicadas = connection.execute("""
            SELECT COUNT(*)
            FROM (
                SELECT data
                FROM clima_diario
                GROUP BY data
                HAVING COUNT(*) > 1
            )
        """).fetchone()[0]

        # 3. Valores NULL
        valores_nulos = connection.execute("""
            SELECT
                COUNT(*) FILTER (WHERE data IS NULL) +
                COUNT(*) FILTER (WHERE temperatura_minima IS NULL) +
                COUNT(*) FILTER (WHERE temperatura_maxima IS NULL) +
                COUNT(*) FILTER (WHERE precipitacao IS NULL)
            FROM clima_diario
        """).fetchone()[0]

        # 4. Temperaturas inconsistentes
        temperaturas_inconsistentes = connection.execute("""
            SELECT COUNT(*)
            FROM clima_diario
            WHERE temperatura_minima > temperatura_maxima
        """).fetchone()[0]

        # 5. Precipitação negativa
        precipitacao_negativa = connection.execute("""
            SELECT COUNT(*)
            FROM clima_diario
            WHERE precipitacao < 0
        """).fetchone()[0]

        # 6. Conferência do período
        periodo = connection.execute("""
            SELECT
                MIN(data),
                MAX(data),
                COUNT(DISTINCT data)
            FROM clima_diario
        """).fetchone()

        primeira_data, ultima_data, dias_registrados = periodo

        # Exibição dos resultados
        print("\n===== VERIFICAÇÃO DE QUALIDADE =====")

        print("\n1. Quantidade de registros:")
        print(f"{quantidade_registros} registros")
        print("Resultado:", "APROVADO" if quantidade_registros == 30 else "VERIFICAR")

        print("\n2. Datas duplicadas:")
        print(f"{datas_duplicadas} ocorrências")
        print("Resultado:", "APROVADO" if datas_duplicadas == 0 else "VERIFICAR")

        print("\n3. Valores NULL:")
        print(f"{valores_nulos} ocorrências")
        print("Resultado:", "APROVADO" if valores_nulos == 0 else "VERIFICAR")

        print("\n4. Temperaturas inconsistentes:")
        print(f"{temperaturas_inconsistentes} ocorrências")
        print("Resultado:", "APROVADO" if temperaturas_inconsistentes == 0 else "VERIFICAR")

        print("\n5. Precipitação negativa:")
        print(f"{precipitacao_negativa} ocorrências")
        print("Resultado:", "APROVADO" if precipitacao_negativa == 0 else "VERIFICAR")

        print("\n6. Período dos registros:")
        print(f"Primeira data: {primeira_data}")
        print(f"Última data: {ultima_data}")
        print(f"Dias registrados: {dias_registrados}")

        periodo_valido = (
            primeira_data is not None
            and ultima_data is not None
            and primeira_data.strftime("%Y-%m-%d") == "2026-10-01"
            and ultima_data.strftime("%Y-%m-%d") == "2026-10-30"
            and dias_registrados == 30
        )

        print("Resultado:", "APROVADO" if periodo_valido else "VERIFICAR")

        print("\n===== FIM DA VERIFICAÇÃO =====")

    finally:
        connection.close()


if __name__ == "__main__":
    validar_dados()
