
import streamlit as st

from produto import Produto
from venda import Venda

from pagamento import (
    PagamentoPix,
    PagamentoDebito,
    PagamentoDinheiro,
    PagamentoCartao
)

st.set_page_config(
    page_title="SISVENDA",
    page_icon="🛒",
    layout="wide"
)

if "produtos" not in st.session_state:
    st.session_state.produtos = []

# ESTILO VISUAL
st.markdown("""
<style>
    .main {
        background-color: #f5f7fb;
    }

    .block-container {
        padding-top: 2rem;
    }

    .titulo {
        color: #172554;
        font-size: 36px;
        font-weight: 800;
    }

    .subtitulo {
        color: #64748b;
        font-size: 16px;
    }

    .card {
        background-color: white;
        padding: 25px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
    }

    .card h3 {
        color: #64748b;
        font-size: 16px;
    }

    .card h2 {
        color: #172554;
        font-size: 30px;
    }
</style>
""", unsafe_allow_html=True)

# MENU LATERAL
st.sidebar.title("🛒 SISVENDA")
st.sidebar.caption("Sistema de gerenciamento")

st.sidebar.divider()

opcao = st.sidebar.radio(
    "MENU PRINCIPAL",
    [
        "Início",
        "Cadastrar produto",
        "Listar produtos",
        "Alterar produto",
        "Realizar venda",
        "Relatório de vendas",
    ]
)

# PAINEL INICIAL
if opcao == "Início":

    st.markdown(
        '<div class="titulo">Painel inicial</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitulo">Bem-vindo ao sistema de gerenciamento de vendas.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            <h3>📦 Produtos cadastrados</h3>
            <h2>0</h2>
            <p>Produtos no sistema</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <h3>🛍️ Vendas realizadas</h3>
            <h2>0</h2>
            <p>Vendas registradas</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            <h3>💰 Total arrecadado</h3>
            <h2>R$ 0,00</h2>
            <p>Valor das vendas</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.divider()

    st.subheader("Sobre o SISVENDA")

    st.write(
        "O SISVENDA é um sistema desenvolvido para "
        "facilitar o gerenciamento de produtos, estoque "
        "e vendas, permitindo organizar as operações "
        "de maneira simples e eficiente."
    )

    st.info("Selecione uma opção no menu lateral para começar.")


# CADASTRAR PRODUTO
elif opcao == "Cadastrar produto":

    st.title("📦 Cadastro de produtos")
    st.write("Preencha os campos abaixo para adicionar um produto.")

    with st.form("form_cadastro"):

        descricao = st.text_input("Descrição do produto")

        preco = st.number_input(
            "Preço unitário (R$)",
            min_value=0.01,
            step=1.0,
            format="%.2f"
        )

        estoque = st.number_input(
            "Quantidade em estoque",
            min_value=0,
            step=1
        )

        cadastrar = st.form_submit_button(
            "Cadastrar produto",
            use_container_width=True
        )

        if cadastrar:

            if descricao.strip():

                produto = Produto(
                    descricao,
                    preco,
                    estoque
                )

                st.session_state.produtos.append(produto)

                st.success("Produto cadastrado com sucesso!")

            else:
                st.error("Informe a descrição do produto.")


# LISTAR PRODUTOS
elif opcao == "Listar produtos":

    st.title("📋 Produtos cadastrados")

    if st.session_state.produtos:

        dados = []

        for i, produto in enumerate(st.session_state.produtos):

            dados.append({
                "Código": i + 1,
                "Descrição": produto.descricao,
                "Preço": f"R$ {produto.preco_unitario:.2f}",
                "Estoque": produto.estoque
            })

        st.dataframe(
            dados,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Total de produtos cadastrados: {len(dados)}"
        )

    else:
        st.info("Ainda não existem produtos cadastrados.")


# ALTERAR PRODUTO
elif opcao == "Alterar produto":

    st.title("✏️ Alterar produto")
    st.write("Selecione um produto para editar suas informações.")

    if st.session_state.produtos:

        produtos = st.session_state.produtos

        opcoes = [
            f"{i + 1} - {produto.descricao}"
            for i, produto in enumerate(produtos)
        ]

        selecionado = st.selectbox(
            "Selecione o produto:",
            opcoes
        )

        indice = opcoes.index(selecionado)
        produto = produtos[indice]

        with st.form("form_alterar"):

            nova_descricao = st.text_input(
                "Descrição",
                value=produto.descricao
            )

            novo_preco = st.number_input(
                "Preço unitário (R$)",
                min_value=0.01,
                value=float(produto.preco_unitario),
                step=1.0
            )

            novo_estoque = st.number_input(
                "Quantidade em estoque",
                min_value=0,
                value=int(produto.estoque),
                step=1
            )

            salvar = st.form_submit_button(
                "Salvar alterações",
                use_container_width=True
            )

            if salvar:

                if nova_descricao.strip():

                    produto.descricao = nova_descricao
                    produto.preco_unitario = novo_preco

                    diferenca = int(novo_estoque) - produto.estoque

                    if diferenca > 0:
                        produto.incrementar_estoque(diferenca)

                    elif diferenca < 0:
                        produto.decrementar_estoque(abs(diferenca))

                    st.success("Produto atualizado com sucesso!")

                else:
                    st.error("A descrição não pode ficar vazia.")

    else:
        st.info("Cadastre um produto antes de realizar alterações.")


# REALIZAR VENDA
elif opcao == "Realizar venda":

    st.title("🛒 Realizar venda")
    st.write("Selecione os produtos e informe as quantidades.")

    if not st.session_state.produtos:

        st.warning("Cadastre produtos antes de realizar uma venda.")

    else:

        if "vendas" not in st.session_state:
            st.session_state.vendas = []

        if "carrinho" not in st.session_state:
            st.session_state.carrinho = {}

        produtos = st.session_state.produtos

        opcoes = [
            f"{i + 1} - {p.descricao} (Estoque: {p.estoque})"
            for i, p in enumerate(produtos)
            if p.estoque > 0
        ]

        if opcoes:

            selecionado = st.selectbox(
                "Selecione o produto:",
                opcoes
            )

            indice = int(selecionado.split(" - ")[0]) - 1
            produto = produtos[indice]

            quantidade = st.number_input(
                "Quantidade:",
                min_value=1,
                max_value=produto.estoque,
                step=1
            )

            if st.button("Adicionar ao carrinho"):

                atual = st.session_state.carrinho.get(indice, 0)

                if atual + quantidade <= produto.estoque:
                    st.session_state.carrinho[indice] = atual + quantidade
                    st.success("Produto adicionado ao carrinho!")
                else:
                    st.error("Quantidade maior que o estoque disponível.")

        else:
            st.warning("Não existem produtos com estoque disponível.")

        st.divider()

        st.subheader("🛍️ Carrinho de compras")

        total = 0

        if st.session_state.carrinho:

            for indice, quantidade in st.session_state.carrinho.items():

                produto = produtos[indice]
                subtotal = produto.preco_unitario * quantidade
                total += subtotal

                st.write(
                    f"**{produto.descricao}** — "
                    f"{quantidade} unidade(s) — "
                    f"R$ {subtotal:.2f}"
                )

            st.markdown(f"### Total: R$ {total:.2f}")

            pagamento_escolhido = st.selectbox(
                "Forma de pagamento:",
                ["Pix", "Débito", "Dinheiro", "Cartão"]
            )

            if st.button("Finalizar venda", type="primary"):

                formas = {
                    "Pix": PagamentoPix,
                    "Débito": PagamentoDebito,
                    "Dinheiro": PagamentoDinheiro,
                    "Cartão": PagamentoCartao
                }

                pagamento = formas[pagamento_escolhido]()
                venda = Venda(pagamento)

                sucesso = True

                for indice, quantidade in st.session_state.carrinho.items():

                    produto = produtos[indice]

                    if not venda.adicionar_item(produto, quantidade):
                        sucesso = False
                        break

                if sucesso:

                    valor_final = venda.finalizar_venda()

                    st.session_state.vendas.append({
                        "venda": venda,
                        "valor_final": valor_final
                    })

                    st.session_state.carrinho = {}

                    st.success("Venda realizada com sucesso!")

                    st.metric(
                        "Valor final da venda",
                        f"R$ {valor_final:.2f}"
                    )

                    st.rerun()

                else:
                    st.error("Não foi possível concluir a venda.")

        else:
            st.info("Seu carrinho está vazio.")


# RELATÓRIO DE VENDAS
elif opcao == "Relatório de vendas":

    st.title("📊 Relatório de vendas")
    st.write("Resumo das vendas realizadas no SISVENDA.")

    if "vendas" not in st.session_state:
        st.session_state.vendas = []

    vendas = st.session_state.vendas

    if vendas:

        total_vendas = len(vendas)

        faturamento = sum(
            registro["valor_final"]
            for registro in vendas
        )

        quantidade_produtos = sum(
            item.quantidade
            for registro in vendas
            for item in registro["venda"].itens
        )

        st.divider()

        col1, col2, col3 = st.columns(3)

        col1.metric("Vendas realizadas", total_vendas)
        col2.metric("Faturamento", f"R$ {faturamento:.2f}")
        col3.metric("Itens vendidos", quantidade_produtos)

        st.divider()

        st.subheader("Detalhamento das vendas")

        for numero, registro in enumerate(vendas, start=1):

            venda = registro["venda"]
            valor_final = registro["valor_final"]

            with st.expander(f"Venda #{numero}"):

                st.write(
                    "Forma de pagamento:",
                    type(venda.pagamento).__name__.replace("Pagamento", "")
                )

                st.write(
                    f"Total dos produtos: R$ "
                    f"{venda.calcular_valor_total():.2f}"
                )

                st.write(f"Valor final: R$ {valor_final:.2f}")

                st.write("Produtos:")

                for item in venda.itens:
                    st.write(
                        f"- {item.produto.descricao} | "
                        f"{item.quantidade} unidade(s) | "
                        f"R$ {item.valor:.2f}"
                    )

    else:
        st.info("Ainda não existem vendas registradas.")



