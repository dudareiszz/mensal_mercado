
from produto import Produto
from venda import Venda

from pagamento import (
    PagamentoPix,
    PagamentoDebito,
    PagamentoDinheiro,
    PagamentoCartao
)

produtos = []
vendas = []

def menu():
    while True:
        print("\n==============================")
        print("       SISTEMA DE VENDAS")
        print("==============================")
        print("1 - Cadastrar produto")
        print("2 - Alterar produto")
        print("3 - Listar produtos")
        print("4 - Realizar venda")
        print("5 - Relatório de vendas")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            print("Cadastro de produto")

        elif opcao == "2":
            print("Alteração de produto")

        elif opcao == "3":
            print("Listagem de produtos")

        elif opcao == "4":
            print("Realizar venda")

        elif opcao == "5":
            print("Relatório de vendas")

        elif opcao == "0":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida!")

menu()
