import requests
import json
from pathlib import Path

def extrair_dados_ibge(url, caminho_saida):

    print("Iniciando extração de dados...")

    response = requests.get(url)

    if response.status_code == 200:
        dados = response.json()

        with open(caminho_saida, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=4)

        print("Dados extraídos com sucesso!")
        print("Arquivo salvo em:", caminho_saida)

    else:
        print("Erro na requisição:", response.status_code)

url = "https://servicodados.ibge.gov.br/api/v1/localidades/estados/15/municipios"

pasta_dados = Path("data")
pasta_dados.mkdir(exist_ok=True)

arquivo_saida = pasta_dados / "estados_ibge.json"

extrair_dados_ibge(url, arquivo_saida)