import sqlite3
from pathlib import Path

DB_PATH = Path("data/ibge.db")

SQL_CREATE = """
-- Tabela de regiões do Brasil
CREATE TABLE IF NOT EXISTS regioes (
    id_regiao   INTEGER PRIMARY KEY,
    sigla       TEXT    NOT NULL,
    nome        TEXT    NOT NULL
);

-- Tabela de unidades federativas
CREATE TABLE IF NOT EXISTS ufs (
    id_uf       INTEGER PRIMARY KEY,
    sigla       TEXT    NOT NULL,
    nome        TEXT    NOT NULL,
    id_regiao   INTEGER NOT NULL,
    FOREIGN KEY (id_regiao) REFERENCES regioes(id_regiao)
);

-- Tabela de mesorregiões
CREATE TABLE IF NOT EXISTS mesorregioes (
    id_mesorregiao  INTEGER PRIMARY KEY,
    nome            TEXT    NOT NULL,
    id_uf           INTEGER NOT NULL,
    FOREIGN KEY (id_uf) REFERENCES ufs(id_uf)
);

-- Tabela de microrregiões
CREATE TABLE IF NOT EXISTS microrregioes (
    id_microrregiao INTEGER PRIMARY KEY,
    nome            TEXT    NOT NULL,
    id_mesorregiao  INTEGER NOT NULL,
    FOREIGN KEY (id_mesorregiao) REFERENCES mesorregioes(id_mesorregiao)
);

-- Tabela de regiões intermediárias
CREATE TABLE IF NOT EXISTS regioes_intermediarias (
    id_regiao_intermediaria INTEGER PRIMARY KEY,
    nome                    TEXT    NOT NULL,
    id_uf                   INTEGER NOT NULL,
    FOREIGN KEY (id_uf) REFERENCES ufs(id_uf)
);

-- Tabela de regiões imediatas
CREATE TABLE IF NOT EXISTS regioes_imediatas (
    id_regiao_imediata      INTEGER PRIMARY KEY,
    nome                    TEXT    NOT NULL,
    id_regiao_intermediaria INTEGER NOT NULL,
    FOREIGN KEY (id_regiao_intermediaria) REFERENCES regioes_intermediarias(id_regiao_intermediaria)
);

-- Tabela principal de municípios
CREATE TABLE IF NOT EXISTS municipios (
    id_municipio        INTEGER PRIMARY KEY,
    nome                TEXT    NOT NULL,
    id_microrregiao     INTEGER NOT NULL,
    id_regiao_imediata  INTEGER NOT NULL,
    FOREIGN KEY (id_microrregiao)    REFERENCES microrregioes(id_microrregiao),
    FOREIGN KEY (id_regiao_imediata) REFERENCES regioes_imediatas(id_regiao_imediata)
);
"""

def criar_banco():
    print(f"Criando banco de dados em: {DB_PATH}")
    DB_PATH.parent.mkdir(exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.executescript(SQL_CREATE)
    conn.commit()
    conn.close()

    print("Banco de dados criado com sucesso!")


if __name__ == "__main__":
    criar_banco()