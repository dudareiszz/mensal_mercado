
import sqlite3
from produto import Produto


class ProdutoDAO:

    def __init__(self):
        self.conexao = sqlite3.connect("mercado.db")
        self.cursor = self.conexao.cursor()

    def adicionar(self, produto: Produto):
        self.cursor.execute("""
            INSERT INTO produto (codigo, descricao, preco_unitario, estoque)
            VALUES (?, ?, ?, ?)
        """, (
            produto.codigo,
            produto.descricao,
            produto.preco_unitario,
            produto.estoque
        ))

        self.conexao.commit()
        
        
      
    def alterar(self, produto: Produto):
     self.cursor.execute("""
        UPDATE produto
        SET descricao = ?, preco_unitario = ?, estoque = ?
        WHERE codigo = ?
    """, (
        produto.descricao,
        produto.preco_unitario,
        produto.estoque,
        produto.codigo
    ))

     self.conexao.commit()
