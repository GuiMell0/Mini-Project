from interfaces import IServiceDesconto, IServicePagamento, IServiceNotificacao, IServiceNotificacao, IServicePagamento

# Função de Desconto
class DescontoPremium(IServiceDesconto):
    def calcular_desconto(self, subtotal: float) -> float:
        return subtotal * 0.15 

class SemDesconto(IServiceDesconto):
    def calcular_desconto(self, subtotal: float) -> float:
        return 0.0

# Funções de Pagamento
class PagamentoPix(IServicePagamento):
    def processar_pagamento(self, valor: float) -> bool:
        print(f"⚡ Conectando ao Banco Central... Pagamento de R$ {valor:.2f} aprovado via Pix.")
        return True

class PagamentoCartao(IServicePagamento):
    def processar_pagamento(self, valor: float) -> bool:
        print(f"💳 Processando operadora... Pagamento de R$ {valor:.2f} aprovado no Cartão.")
        return True

# Função de Notificação
class NotificacaoEmail(IServiceNotificacao):
    def enviar_notificacao(self, cliente, mensagem: str):
        print(f"📧 [E-mail enviado para {cliente.email}]: Olá {cliente.nome}, {mensagem}")