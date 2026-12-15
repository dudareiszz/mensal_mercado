import sqlite3

conexao = sqlite3.connect("mercado.db")

cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS produto (
    codigo INTEGER PRIMARY KEY,
    descricao TEXT NOT NULL,
    preco_unitario REAL NOT NULL,
    estoque INTEGER DEFAULT 0
)
""")

conexao.commit()
conexao.close()