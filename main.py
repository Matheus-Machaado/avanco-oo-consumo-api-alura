from fastapi import FastAPI, Query
import requests

app = FastAPI()

@app.get("/api/hello")
def hello_word():
    """Endpoint para Hello Word"""
    return {"Hello": "World"}

@app.get("/api/restaurantes/")
def get_restaurante(restaurante:str = Query(None)):
    url = "https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json"
    response = requests.get(url)

    if response.status_code != 200:
        return {"status": "error", "mensagem": f"Erro - {response.status_code}"}

    dados_json = response.json()
    if restaurante is None:
        return {"status": "sucess", "restaurante": "todos", "dados_restaurante": dados_json}

    dados_restaurante = []
    for item in dados_json:
        empresa = item.get("Company", None)
        if empresa == restaurante:
            dados_restaurante.append(item)

    return {"status": "sucess", "restaurante": restaurante, "dados_restaurante": dados_restaurante}