import sqlite3
from db.mongo_db import buscar_pontos

def init_db():
    conn = sqlite3.connect('dados.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS cidades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        estado TEXT,
        pais TEXT
    )
    ''')

    cursor.execute('''
    INSERT INTO cidades (nome, estado, pais) VALUES
    ('João Pessoa', 'Paraíba', 'Brasil'),
    ('Recife', 'Pernambuco', 'Brasil')
    ''')

    conn.commit()
    conn.close()

def buscar_pontos_por_cidade(cidade):
    conn = sqlite3.connect('dados.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM cidades WHERE nome=?", (cidade,))
    cidade_db = cursor.fetchone()
    conn.close()
    
    if cidade_db:
        return buscar_pontos(cidade=cidade_db[1])
    else:
        return []

