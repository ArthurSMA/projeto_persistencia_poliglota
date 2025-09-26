import math
from db.mongo_db import buscar_pontos 

def calcular_distancia(lat1, long1, lat2, long2):
    R = 6371  # Raio da terra em Km
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(long2 - long1)

    a = math.sin(dlat / 2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    distancia = R * c
    return distancia

def locais_proximos(lat, lon, raio_km):
    pontos = buscar_pontos()
    pontos_proximos = []
    for ponto in pontos:
        dist = calcular_distancia(lat, lon, ponto['coordenadas']['latitude'], ponto['coordenadas']['longitude'])
        if dist <= raio_km:
            pontos_proximos.append(ponto)
    
    return pontos_proximos
