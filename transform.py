import json
import pandas as pd
from pathlib import Path

def transformar_dados(caminho_entrada, caminho_saida):
    print("transformação dos dados foi iniciada")

    with open(caminho_entrada, "r", encoding="utf-8") as f:
        dados = json.load(f)

    registros = []
    for item in dados:
        registro = {
            "id_municipio":          item["id"],
            "nome_municipio":        item["nome"].strip().title(),
            "id_microrregiao":       item["microrregiao"]["id"],
            "nome_microrregiao":     item["microrregiao"]["nome"].strip(),
            "id_mesorregiao":        item["microrregiao"]["mesorregiao"]["id"],
            "nome_mesorregiao":      item["microrregiao"]["mesorregiao"]["nome"].strip(),
            "id_uf":                 item["microrregiao"]["mesorregiao"]["UF"]["id"],
            "sigla_uf":              item["microrregiao"]["mesorregiao"]["UF"]["sigla"],
            "nome_uf":               item["microrregiao"]["mesorregiao"]["UF"]["nome"].strip(),
            "id_regiao":             item["microrregiao"]["mesorregiao"]["UF"]["regiao"]["id"],
            "sigla_regiao":          item["microrregiao"]["mesorregiao"]["UF"]["regiao"]["sigla"],
            "nome_regiao":           item["microrregiao"]["mesorregiao"]["UF"]["regiao"]["nome"].strip(),
            "id_regiao_imediata":    item["regiao-imediata"]["id"],
            "nome_regiao_imediata":  item["regiao-imediata"]["nome"].strip(),
            "id_regiao_intermediaria": item["regiao-imediata"]["regiao-intermediaria"]["id"],
            "nome_regiao_intermediaria": item["regiao-imediata"]["regiao-intermediaria"]["nome"].strip(),
        }
        registros.append(registro)

    df = pd.DataFrame(registros)

    df.drop_duplicates(subset=["id_municipio"], inplace=True)

    colunas_int = [
        "id_municipio", "id_microrregiao", "id_mesorregiao",
        "id_uf", "id_regiao", "id_regiao_imediata", "id_regiao_intermediaria"
    ]
    for col in colunas_int:
        df[col] = df[col].astype(int)

    print(f"Total de municípios transformados: {len(df)}")
    print(df.head(3).to_string())

    df.to_csv(caminho_saida, index=False, encoding="utf-8")
    print(f"\nDados transformados salvos em: {caminho_saida}")

    return df


if __name__ == "__main__":
    caminho_entrada = Path("data/municipios_ibge.json")
    caminho_saida   = Path("data/municipios_transformados.csv")
    transformar_dados(caminho_entrada, caminho_saida)