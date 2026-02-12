import requests

url = "https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json"
response = requests.get(url)

if response.status_code == 200:
    dados_json = response.json()

    dados_restaurante = {}
    for item in dados_json:
        empresa = item.get("Company", None)
        if empresa not in dados_restaurante:
            dados_restaurante[empresa] = []

        dados_restaurante[empresa].append({
            "item": item.get("Item", None),
            "price": item.get("price", None),
            "description": item.get("description", None)
        })

    print(dados_restaurante["McDonald’s"])
else:
    print(f"Ero na requisicao: {response.status_code}")