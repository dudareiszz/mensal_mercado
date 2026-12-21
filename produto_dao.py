import sqlite3
from produto import Produto


class ProdutoDAO:
    def __init__(self, banco="vendas.db"):
        self.conn = sqlite3.connect(banco)
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS produtos (
                codigo INTEGER PRIMARY KEY,
                descricao TEXT,
                preco_unitario REAL,
                estoque INTEGER
            )
        """)
        self.conn.commit()

    def adicionar(self, produto: Produto):
        self.cursor.execute(
            "INSERT INTO produtos VALUES (?, ?, ?, ?)",
            (produto.codigo, produto.descricao, produto.preco_unitario, produto.estoque),
        )
        self.conn.commit()

    def alterar(self, produto: Produto):
        self.cursor.execute(
            "UPDATE produtos SET descricao=?, preco_unitario=?, estoque=? WHERE codigo=?",
            (produto.descricao, produto.preco_unitario, produto.estoque, produto.codigo),
        )
        self.conn.commit()

    def remover(self, produto: Produto):
        self.cursor.execute("DELETE FROM produtos WHERE codigo=?", (produto.codigo,))
        self.conn.commit()

    def pesquisar(self, codigo: int) -> Produto:
        self.cursor.execute("SELECT * FROM produtos WHERE codigo=?", (codigo,))
        linha = self.cursor.fetchone()
        if linha:
            return Produto(linha[1], linha[2], linha[0], linha[3])
        return None

    def listar(self) -> list[Produto]:
        self.cursor.execute("SELECT * FROM produtos")
        return [Produto(l[1], l[2], l[0], l[3]) for l in self.cursor.fetchall()]
