from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client['geodados']
colecao = db['pontos_de_interesse']

def adicionar_ponto(nome_local, cidade, latitude, longitude, descricao):
    ponto = {
        "nome_local": nome_local,
        "cidade": cidade,
        "coordenadas": {
            "latitude": latitude,
            "longitude": longitude
        },
        "descricao": descricao
    }
    colecao.insert_one(ponto)

def buscar_pontos(cidade=None):
    if cidade:
        return colecao.find({"cidade": cidade, })
    else:
        return colecao.find()
