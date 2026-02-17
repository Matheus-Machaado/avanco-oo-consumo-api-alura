import requests
import json

url = "https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json"
response = requests.get(url)

dados_restaurante = {}
if response.status_code == 200:
    dados_json = response.json()

    for item in dados_json:
        empresa = item.get("Company", None)
        if empresa not in dados_restaurante:
            dados_restaurante[empresa] = []

        dados_restaurante[empresa].append({
            "item": item.get("Item", None),
            "price": item.get("price", None),
            "description": item.get("description", None)
        })
else:
    print(f"Ero na requisicao: {response.status_code}")

for nome_restaurante, dados in dados_restaurante.items():
    nome_arquivo = f"{nome_restaurante}.json"

    try:
        with open(nome_arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=4)
        print(f"Arquivo '{nome_arquivo}' gerado com sucesso!")
    except Exception as e:
        print(f"Erro ao gerar arquivo '{nome_arquivo}': {e}")