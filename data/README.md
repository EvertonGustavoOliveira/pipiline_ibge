# Pipeline de Dados

Este projeto implementa a etapa de **extração de dados (Extract)** de uma pipeline de dados utilizando a API pública do IBGE.

## Fonte de dados
API do IBGE: https://servicodados.ibge.gov.br/api/v1/localidades/estados/15/municipios


## Tecnologias utilizadas

- Python
- requests
- JSON

## Funcionamento

O script `extract.py` realiza uma requisição HTTP para a API do IBGE e salva os dados retornados em formato JSON na pasta `data`.