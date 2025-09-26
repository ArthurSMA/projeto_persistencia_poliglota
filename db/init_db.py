import sqlite3

def inicializar_db():
    conn = sqlite3.connect('../dados.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS cidades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        estado TEXT NOT NULL,
        pais TEXT NOT NULL
    );
    ''')

    cidades = [
        ('Brasília', 'DF', 'Brasil'),
        ('João Pessoa', 'Paraíba', 'Brasil'),
        ('Recife', 'Pernambuco', 'Brasil')
    ]

    cursor.executemany('''
    INSERT INTO cidades (nome, estado, pais) VALUES (?, ?, ?)
    ''', cidades)

    conn.commit()
    conn.close()
    print("Banco de dados inicializado com sucesso!")

if __name__ == "__main__":
    inicializar_db()
