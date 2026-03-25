import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH  = Path("data/ibge.db")
CSV_PATH = Path("data/municipios_transformados.csv")


def carregar_dados(df, conn):
    cursor = conn.cursor()

    regioes = df[["id_regiao", "sigla_regiao", "nome_regiao"]].drop_duplicates()
    for _, row in regioes.iterrows():
        cursor.execute(
            "INSERT OR IGNORE INTO regioes (id_regiao, sigla, nome) VALUES (?, ?, ?)",
            (row.id_regiao, row.sigla_regiao, row.nome_regiao)
        )

   
    ufs = df[["id_uf", "sigla_uf", "nome_uf", "id_regiao"]].drop_duplicates()
    for _, row in ufs.iterrows():
        cursor.execute(
            "INSERT OR IGNORE INTO ufs (id_uf, sigla, nome, id_regiao) VALUES (?, ?, ?, ?)",
            (row.id_uf, row.sigla_uf, row.nome_uf, row.id_regiao)
        )

    meso = df[["id_mesorregiao", "nome_mesorregiao", "id_uf"]].drop_duplicates()
    for _, row in meso.iterrows():
        cursor.execute(
            "INSERT OR IGNORE INTO mesorregioes (id_mesorregiao, nome, id_uf) VALUES (?, ?, ?)",
            (row.id_mesorregiao, row.nome_mesorregiao, row.id_uf)
        )

    micro = df[["id_microrregiao", "nome_microrregiao", "id_mesorregiao"]].drop_duplicates()
    for _, row in micro.iterrows():
        cursor.execute(
            "INSERT OR IGNORE INTO microrregioes (id_microrregiao, nome, id_mesorregiao) VALUES (?, ?, ?)",
            (row.id_microrregiao, row.nome_microrregiao, row.id_mesorregiao)
        )

    r_inter = df[["id_regiao_intermediaria", "nome_regiao_intermediaria", "id_uf"]].drop_duplicates()
    for _, row in r_inter.iterrows():
        cursor.execute(
            "INSERT OR IGNORE INTO regioes_intermediarias (id_regiao_intermediaria, nome, id_uf) VALUES (?, ?, ?)",
            (row.id_regiao_intermediaria, row.nome_regiao_intermediaria, row.id_uf)
        )

    r_imed = df[["id_regiao_imediata", "nome_regiao_imediata", "id_regiao_intermediaria"]].drop_duplicates()
    for _, row in r_imed.iterrows():
        cursor.execute(
            "INSERT OR IGNORE INTO regioes_imediatas (id_regiao_imediata, nome, id_regiao_intermediaria) VALUES (?, ?, ?)",
            (row.id_regiao_imediata, row.nome_regiao_imediata, row.id_regiao_intermediaria)
        )

    municipios = df[["id_municipio", "nome_municipio", "id_microrregiao", "id_regiao_imediata"]].drop_duplicates()
    for _, row in municipios.iterrows():
        cursor.execute(
            "INSERT OR IGNORE INTO municipios (id_municipio, nome, id_microrregiao, id_regiao_imediata) VALUES (?, ?, ?, ?)",
            (row.id_municipio, row.nome_municipio, row.id_microrregiao, row.id_regiao_imediata)
        )

    conn.commit()

def verificar_carga(conn):
    cursor = conn.cursor()
    tabelas = ["regioes", "ufs", "mesorregioes", "microrregioes",
               "regioes_intermediarias", "regioes_imediatas", "municipios"]
    print("\nVerificação da carga")
    for tabela in tabelas:
        cursor.execute(f"SELECT COUNT(*) FROM {tabela}")
        total = cursor.fetchone()[0]
        print(f"  {tabela}: {total} registros")


def load():
    if not CSV_PATH.exists():
        print(f"Arquivo transformado não encontrado: {CSV_PATH}")
        print("Execute transform.py primeiro.")
        return

    if not DB_PATH.exists():
        print(f"Banco de dados não encontrado: {DB_PATH}")
        print("Execute create_db.py primeiro.")
        return

    print(f"Carregando dados de {CSV_PATH} para {DB_PATH}...")

    df = pd.read_csv(CSV_PATH, encoding="utf-8")
    conn = sqlite3.connect(DB_PATH)

    carregar_dados(df, conn)
    verificar_carga(conn)

    conn.close()
    print("\nCarga concluída com sucesso!")


if __name__ == "__main__":
    load()