# app.py
import streamlit as st
import folium
from db.mongo_db import buscar_pontos, adicionar_ponto
from db.sqlite_db import buscar_pontos_por_cidade
from geocalc import calcular_distancia
from streamlit_folium import st_folium

st.title('Geo-Processamento com Persistência Poliglota')

st.header("Adicionar Novo Ponto de Interesse")
nome_local = st.text_input("Nome do Local")
cidade = st.text_input("Cidade")
latitude = st.number_input("Latitude", format="%.5f")
longitude = st.number_input("Longitude", format="%.5f")
descricao = st.text_area("Descrição")

if st.button("Adicionar Ponto"):
    adicionar_ponto(nome_local, cidade, latitude, longitude, descricao)
    st.success("Ponto de interesse adicionado com sucesso!")

st.header("Listar Pontos de Interesse por Cidade")
cidade_busca = st.text_input("Cidade para buscar", "")
if cidade_busca:
    pontos = buscar_pontos_por_cidade(cidade_busca)
    if pontos:
        for ponto in pontos:
            st.write(f"{ponto['nome_local']} - {ponto['descricao']}")
    else:
        st.warning("Nenhum ponto encontrado para essa cidade.")

st.header("Mapa de Pontos de Interesse")
mapa = folium.Map(location=[-7.11532, -34.861], zoom_start=13)
for ponto in buscar_pontos():
    folium.Marker(
        location=[ponto['coordenadas']['latitude'], ponto['coordenadas']['longitude']],
        popup=ponto['nome_local']
    ).add_to(mapa)

st_folium(mapa, width=700)

st.header("Calcular Distância")
latitude1 = st.number_input("Latitude 1", format="%.5f")
longitude1 = st.number_input("Longitude 1", format="%.5f")
latitude2 = st.number_input("Latitude 2", format="%.5f")
longitude2 = st.number_input("Longitude 2", format="%.5f")

if st.button("Calcular Distância"):
    distancia = calcular_distancia(latitude1, longitude1, latitude2, longitude2)
    st.write(f'Distância entre os pontos: {distancia:.2f} km')
