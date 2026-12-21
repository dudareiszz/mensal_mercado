
from produto import Produto
from produto_dao import ProdutoDAO

dao = ProdutoDAO()

p1 = Produto("Caneta", 2.50, 1, 100)
dao.adicionar(p1)

print("Listar:", [(p.codigo, p.descricao, p.preco_unitario, p.estoque) for p in dao.listar()])

p = dao.pesquisar(1)
print("Pesquisar:", p.descricao, p.estoque)

p.descricao = "Caneta Azul"
p.decrementar_estoque(10)
dao.alterar(p)
print("Alterar:", dao.pesquisar(1).descricao, dao.pesquisar(1).estoque)

dao.remover(p)
print("Após remover:", dao.listar())
