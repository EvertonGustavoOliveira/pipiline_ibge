# Pipeline de Dados

Este projeto implementa uma pipeline de dados completa (ETL) utilizando a API pública do IBGE, cobrindo as etapas de **Extração (Extract)**, **Transformação (Transform)** e **Carregamento (Load)**.

## Fonte de dados
API do IBGE: https://servicodados.ibge.gov.br/api/v1/localidades/estados/15/municipios

## Tecnologias utilizadas

- Python
- requests
- pandas
- sqlite3
- JSON

## Estrutura do projeto

```
pipeline_do_ibge/
├── data/
│   ├── municipios_ibge.json          # Dados brutos extraídos da API
│   ├── municipios_transformados.csv  # Dados após transformação
│   └── ibge.db                       # Banco de dados SQLite
├── extract.py      # Etapa 1: extração dos dados
├── transform.py    # Etapa 2: transformação e limpeza
├── create_db.py    # Etapa 3: criação do banco de dados
└── load.py         # Etapa 4: carregamento dos dados
```

## Funcionamento

### Extract — `extract.py`
Realiza uma requisição HTTP para a API do IBGE e salva os dados retornados em formato JSON na pasta `data`.

### Transform — `transform.py`
Lê o arquivo JSON bruto e realiza as seguintes transformações:
- Achata a estrutura aninhada do JSON em colunas planas
- Aplica limpeza de strings (strip e padronização de capitalização)
- Remove registros duplicados
- Garante os tipos de dados corretos
- Salva o resultado em CSV (`data/municipios_transformados.csv`)

### Create DB — `create_db.py`
Cria o banco de dados relacional SQLite (`data/ibge.db`) com 7 tabelas que respeitam a hierarquia geográfica do IBGE:
- `regioes`
- `ufs`
- `mesorregioes`
- `microrregioes`
- `regioes_intermediarias`
- `regioes_imediatas`
- `municipios`

### Load — `load.py`
Lê o CSV transformado e carrega os dados em cada tabela do banco, respeitando a ordem das chaves estrangeiras. Ao final, exibe a contagem de registros por tabela.

## Como executar

```bash
python extract.py
python transform.py
python create_db.py
python load.py
```

## Resultado

Ao final da pipeline, o banco de dados contém os 144 municípios do estado do Pará devidamente organizados em tabelas relacionais.
