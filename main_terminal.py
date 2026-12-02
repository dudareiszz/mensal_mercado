
from produto import Produto
from venda import Venda
from pagamento import (
    PagamentoPix,
    PagamentoDebito,
    PagamentoDinheiro,
    PagamentoCartao,
    PagamentoNupay,
)

produtos = []
vendas = []


# Ler números
def ler_numero(mensagem, tipo=float):
    while True:
        try:
            return tipo(input(mensagem))
        except ValueError:
            print("Digite um valor válido!")


# Cadastrar produto
def cadastrar_produto():
    print("\nCADASTRO DE PRODUTO")

    descricao = input("Nome do produto: ").strip()

    if not descricao:
        print("A descrição não pode ficar vazia!")
        return

    preco = ler_numero("Preço unitário: R$ ")

    if preco <= 0:
        print("O preço deve ser maior que zero!")
        return

    estoque = ler_numero("Quantidade em estoque: ", int)

    if estoque < 0:
        print("O estoque não pode ser negativo!")
        return

    produto = Produto(descricao, preco, estoque)
    produtos.append(produto)

    print("\nProduto cadastrado com sucesso!")


# Alterar produto
def alterar_produto():
    print("\nALTERAR PRODUTO")

    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    listar_produtos()

    numero = ler_numero("\nDigite o número do produto: ", int)

    if numero < 1 or numero > len(produtos):
        print("Produto não encontrado!")
        return

    produto = produtos[numero - 1]

    print("\nO que deseja alterar?")
    print("1 - Descrição")
    print("2 - Preço")
    print("3 - Adicionar estoque")
    print("4 - Retirar estoque")

    opcao = input("Escolha: ")

    if opcao == "1":
        nova_descricao = input("Nova descrição: ").strip()

        if nova_descricao:
            produto.descricao = nova_descricao
            print("Descrição alterada!")
        else:
            print("Descrição inválida!")

    elif opcao == "2":
        novo_preco = ler_numero("Novo preço: R$ ")

        if novo_preco > 0:
            produto.preco_unitario = novo_preco
            print("Preço alterado!")
        else:
            print("Preço inválido!")

    elif opcao == "3":
        quantidade = ler_numero("Quantidade para adicionar: ", int)

        if quantidade > 0:
            produto.incrementar_estoque(quantidade)
            print("Estoque atualizado!")
        else:
            print("Quantidade inválida!")

    elif opcao == "4":
        quantidade = ler_numero("Quantidade para retirar: ", int)

        if quantidade > 0 and produto.decrementar_estoque(quantidade):
            print("Estoque atualizado!")
        else:
            print("Quantidade inválida ou estoque insuficiente!")

    else:
        print("Opção inválida!")


# Listar produtos
def listar_produtos():
    print("\nLISTA DE PRODUTOS")

    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    for i, produto in enumerate(produtos):
        print(f"\nProduto {i + 1}")
        print(f"Descrição: {produto.descricao}")
        print(f"Preço: R$ {produto.preco_unitario:.2f}")
        print(f"Estoque: {produto.estoque}")


# Realizar venda
def realizar_venda():
    print("\nREALIZAR VENDA")

    if not produtos:
        print("Não existem produtos cadastrados.")
        return

    print("\nFormas de pagamento:")
    print("1 - Débito")
    print("2 - Pix (5% de desconto)")
    print("3 - Dinheiro (3% de desconto)")
    print("4 - Cartão (5% de acréscimo)")
    print("5 - Nupay (5% de desconto)")

    opcao = input("Escolha o pagamento: ")

    formas_pagamento = {
        "1": PagamentoDebito,
        "2": PagamentoPix,
        "3": PagamentoDinheiro,
        "4": PagamentoCartao,
        "5": PagamentoNupay,
    }

    if opcao not in formas_pagamento:
        print("Forma de pagamento inválida!")
        return

    pagamento = formas_pagamento[opcao]()

    venda = Venda(pagamento)

    while True:
        listar_produtos()

        numero = ler_numero(
            "\nDigite o número do produto (0 para finalizar): ", int
        )

        if numero == 0:
            break

        if numero < 1 or numero > len(produtos):
            print("Produto não encontrado!")
            continue

        produto = produtos[numero - 1]

        quantidade = ler_numero("Quantidade desejada: ", int)

        if venda.adicionar_item(produto, quantidade):
            print("Produto adicionado à venda!")
        else:
            print("Estoque insuficiente ou quantidade inválida!")

    if not venda.itens:
        print("Venda cancelada: nenhum produto foi adicionado.")
        return

    print("\nRESUMO DA VENDA")

    for item in venda.itens:
        print(
            f"{item.produto.descricao} - "
            f"{item.quantidade} unidade(s) - "
            f"R$ {item.valor:.2f}"
        )

    # Finalizar venda
    print("\nFINALIZANDO VENDA...")

    valor_final = venda.finalizar_venda()

    # Gerar comprovante
    print("\n")
    comprovante = venda.gerar_comprovante()
    print(comprovante)

    # Guardar venda no histórico
    vendas.append(venda)

    print("\nVenda realizada com sucesso!")


# Relatório de vendas
def relatorio_vendas():
    print("\nRELATÓRIO DE VENDAS")

    if not vendas:
        print("Nenhuma venda realizada.")
        return

    faturamento = 0

    for venda in vendas:
        print(f"\nVenda ID: {venda.id}")

        for item in venda.itens:
            print(
                f"{item.produto.descricao} - "
                f"{item.quantidade} unidade(s) - "
                f"R$ {item.valor:.2f}"
            )

        total = venda.calcular_valor_total()
        valor_final = venda.pagamento.calcular_valor_final(total)

        print(f"Total dos produtos: R$ {total:.2f}")
        print(f"Forma de pagamento: {type(venda.pagamento).__name__}")
        print(f"Valor final: R$ {valor_final:.2f}")

        faturamento += valor_final

    print("\n==============================")
    print(f"Quantidade de vendas: {len(vendas)}")
    print(f"Faturamento total: R$ {faturamento:.2f}")
    print("==============================")


# Menu principal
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
            cadastrar_produto()

        elif opcao == "2":
            alterar_produto()

        elif opcao == "3":
            listar_produtos()

        elif opcao == "4":
            realizar_venda()

        elif opcao == "5":
            relatorio_vendas()

        elif opcao == "0":
            print("\nEncerrando o sistema...")
            break

        else:
            print("\nOpção inválida!")


menu()



