from datetime import datetime
from item_venda import Item_Venda
from produto import Produto
from pagamento import Pagamento


class Venda:
    _total_vendas = 0

    def __init__(self, pagamento: Pagamento, data_venda=None):
        Venda._total_vendas += 1

        self._id = Venda._total_vendas
        self._valor_total = 0.0
        self._data_venda = data_venda if data_venda is not None else datetime.now()
        self._itens: list[Item_Venda] = []
        self._pagamento = pagamento

    @property
    def id(self):
        return self._id

    @property
    def itens(self):
        return self._itens

    def adicionar_item(self, produto: Produto, quantidade: int):
        if produto.decrementar_estoque(quantidade):
            novo_item = Item_Venda(produto, quantidade)
            self._itens.append(novo_item)
            self._valor_total += novo_item.valor
            return True

        return False

    def remover_item(self, produto: Produto):
        for item in self._itens:
            if item.produto == produto:
                self._itens.remove(item)
                self._valor_total -= item.valor
                produto.incrementar_estoque(item.quantidade)
                return True

        return False

    def calcular_valor_total(self):
        return self._valor_total

    @property
    def pagamento(self):
        return self._pagamento

    @pagamento.setter
    def pagamento(self, pagamento: Pagamento):
        self._pagamento = pagamento

    def finalizar_venda(self):
        total = self.calcular_valor_total()
        valor_final = self._pagamento.calcular_valor_final(total)

        print(f"Forma de pagamento: {type(self._pagamento).__name__}")
        print(f"Total dos itens: R$ {total:.2f}")
        print(f"Valor final: R$ {valor_final:.2f}")

        return valor_final

    def gerar_comprovante(self) -> str:
        total = self.calcular_valor_total()
        valor_final = self._pagamento.calcular_valor_final(total)
        data_fmt = self._data_venda.strftime("%d/%m/%Y %H:%M:%S")

        comprovante = []
        comprovante.append("========== COMPROVANTE DE VENDA ==========")
        comprovante.append(f"ID: {self._id}")
        comprovante.append(f"DATA: {data_fmt}")
        comprovante.append("------------------------------------------")
        comprovante.append("ITENS:")

        for item in self.itens:
            nome = getattr(item.produto, "nome", str(item.produto))
            comprovante.append(
                f"{nome} - {item.quantidade}x: R$ {item.valor:.2f}"
            )

        comprovante.append("------------------------------------------")
        comprovante.append(f"Forma de pagamento: {type(self._pagamento).__name__}")
        comprovante.append(f"Subtotal: R$ {total:.2f}")
        comprovante.append(f"Valor final: R$ {valor_final:.2f}")
        comprovante.append("==========================================")

        return "\n".join(comprovante)

    @staticmethod
    def get_total_vendas():
        return Venda._total_vendas
