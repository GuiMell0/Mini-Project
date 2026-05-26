from dataclasses import dataclass

@dataclass
class Cliente:
    nome: str
    email: str

@dataclass
class Produto:
    nome: str
    preco: float

@dataclass
class ItemPedido:
    produto: Produto
    quantidade: int

    def calcular_total(self) -> float:
        # O próprio item irá saber calcular seu total
        return self.produto.preco * self.quantidade