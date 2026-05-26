from abc import ABC, abstractmethod

class IServiceDesconto(ABC):
    @abstractmethod
    def calcular_desconto(self, subtotal: float) -> float:
        pass

class IServicePagamento(ABC):
    @abstractmethod
    def processar_pagamento(self, valor: float) -> bool:
        pass

class IServiceNotificacao(ABC):
    @abstractmethod
    def enviar_notificacao(self, cliente, mensagem: str):
        pass