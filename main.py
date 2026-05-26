from modelos import Cliente, Produto, ItemPedido
from servicos import DescontoPremium, PagamentoPix, PagamentoCartao, NotificacaoEmail
from pedido import Pedido

def executar_sistema_interativo():
    # Configuração Inicial
    cliente = Cliente(nome="Guilherme", email="gui@email.com")
    notificacao = NotificacaoEmail()
    desconto = DescontoPremium() 
    
    meu_pedido = Pedido(
        cliente=cliente,
        servico_desconto=desconto,
        servico_notificacao=notificacao
    )

    # Catálogo da loja mapeado em um dicionário
    catalogo = {
        "1": Produto(nome="Smartwatch Esportivo", preco=850.0),
        "2": Produto(nome="Tênis Adidas Branco", preco=300.0),
        "3": Produto(nome="Xbox Series S", preco=2500.0),
        "4": Produto(nome="Fone Bluetooth", preco=150.0)
    }

    print(f"\nBem-vindo à loja, {cliente.nome}!")
    print("="*40)

    # Loop de Compra (Carrinho)
    while True:
        print("\nCatálogo de Produtos disponíveis:")
        for chave, produto in catalogo.items():
            print(f"[{chave}] - {produto.nome} (R$ {produto.preco:.2f})")
        print("[0] - Ir para o Checkout")

        escolha_prod = input("\nDigite o código do produto para adicionar ao carrinho: ")

        if escolha_prod == "0":
            if not meu_pedido.itens:
                print("Seu carrinho está vazio. Encerrando o sistema...")
                return
            break
        
        produto_escolhido = catalogo.get(escolha_prod)
        
        if produto_escolhido:
            qtd_str = input(f"Quantas unidades de '{produto_escolhido.nome}'? ")
            try:
                qtd = int(qtd_str)
                if qtd > 0:
                    item = ItemPedido(produto=produto_escolhido, quantidade=qtd)
                    meu_pedido.adicionar_item(item)
                    print(f"{qtd}x '{produto_escolhido.nome}' adicionado ao carrinho!")
                else:
                    print("Quantidade inválida.")
            except ValueError:
                print("Por favor, digite um número inteiro válido.")
        else:
            print("Produto não encontrado. Tente novamente.")

    # Loop de Pagamento
    opcoes_pagamento = {
        "1": PagamentoCartao(),
        "2": PagamentoPix()
    }

    forma_escolhida = None

    while True:
        print("\n" + "="*40)
        print(f"Subtotal atual do carrinho: R$ {meu_pedido.calcular_subtotal():.2f}")
        print("\nSelecione a forma de pagamento:")
        print("[1] - Cartão de Crédito/Débito")
        print("[2] - Pix")
        
        escolha_pag = input("Opção: ")
        forma_escolhida = opcoes_pagamento.get(escolha_pag)
        
        if forma_escolhida:
            break
        else:
            print("Opção de pagamento inválida. Tente novamente.")

    meu_pedido.processar_pedido(servico_pagamento=forma_escolhida)

if __name__ == "__main__":
    executar_sistema_interativo()