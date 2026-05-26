from modelos import Cliente, ItemPedido
from interfaces import IServiceDesconto, IServicePagamento, IServiceNotificacao

class Pedido:
    def __init__(self, cliente: Cliente, 
                 servico_desconto: IServiceDesconto, 
                 servico_notificacao: IServiceNotificacao):
        
        self.cliente = cliente
        self.itens = []
        self.servico_desconto = servico_desconto
        self.servico_notificacao = servico_notificacao
        self.status = "Pendente"

    def adicionar_item(self, item: ItemPedido):
        self.itens.append(item)

    def calcular_subtotal(self) -> float:
        return sum(item.calcular_total() for item in self.itens)

    def processar_pedido(self, servico_pagamento: IServicePagamento):
        print("\n=== Iniciando Processamento do Pedido ===")
        subtotal = self.calcular_subtotal()
        
        desconto = self.servico_desconto.calcular_desconto(subtotal)
        total_a_pagar = subtotal - desconto

        print(f"Subtotal: R$ {subtotal:.2f} | Desconto: R$ {desconto:.2f} | Total: R$ {total_a_pagar:.2f}")

        pagamento_aprovado = servico_pagamento.processar_pagamento(total_a_pagar)

        if pagamento_aprovado:
            self.status = "Aprovado e Pago"
            self.servico_notificacao.enviar_notificacao(self.cliente, f"seu pedido de R$ {total_a_pagar:.2f} foi pago com sucesso!")
        else:
            self.status = "Falhou"
            self.servico_notificacao.enviar_notificacao(self.cliente, "houve um problema ao processar seu pagamento.")