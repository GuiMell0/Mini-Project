# Sistema de Pedidos - Clean Code & SOLID

Este é um mini-projeto desenvolvido em Python para simular o backend de um sistema de pedidos de um e-commerce. O objetivo principal deste repositório é demonstrar a aplicação prática de Clean Code e dos 5 princípios **SOLID** na arquitetura de software.

## Estrutura do Projeto

O sistema foi desenhado de forma modular, com as responsabilidades bem divididas em múltiplos arquivos:

* `modelos.py`: Contém as entidades de dados puros (Cliente, Produto, ItemPedido).
* `interfaces.py`: Define os contratos abstratos do sistema.
* `servicos.py`: Contém as implementações concretas dos especialistas (Tipos de Pagamento, Descontos, Notificações).
* `pedido.py`: Gerencia a regra de negócio central e orquestração da venda.
* `main.py`: Interface interativa via terminal (CLI) e orquestração da injeção de dependências.

---

## Onde cada Princípio SOLID foi aplicado?

### S - Single Responsibility Principle (Princípio da Responsabilidade Única)
Cada classe do sistema possui apenas um motivo para mudar, focando em uma única tarefa. 
* **Onde foi aplicado:** A classe `Pedido` (`pedido.py`) apenas orquestra o fechamento da compra. Ela não sabe calcular porcentagens, não conecta com a API do banco central e não envia e-mails diretamente. Cada uma dessas responsabilidades operacionais foi isolada em serviços menores dentro de `servicos.py` (como a classe `NotificacaoEmail`).

### O - Open/Closed Principle (Princípio do Aberto/Fechado)
O sistema está aberto para expansão (adicionar novas funcionalidades), mas fechado para modificação (não precisamos alterar o código que já funciona).
* **Onde foi aplicado:** Se a loja decidir aceitar "Pagamento em Criptomoeda", basta criar uma nova classe em `servicos.py` herdando de `IServicePagamento`. Não será necessário alterar nenhuma linha de código dentro da classe `Pedido` ou refazer lógicas de `if/else` para que essa nova forma de pagamento seja aceita no checkout.

### L - Liskov Substitution Principle (Princípio da Substituição de Liskov)
As classes derivadas podem substituir suas classes base (contratos) sem quebrar o comportamento do programa.
* **Onde foi aplicado:** No arquivo `main.py`, quando o método `processar_pedido(servico_pagamento)` é acionado, podemos passar dinamicamente tanto um objeto `PagamentoCartao` quanto um objeto `PagamentoPix`. Como ambas as classes cumprem fielmente o contrato abstrato de `IServicePagamento`, o sistema as utiliza de forma intercambiável, rodando perfeitamente.

### I - Interface Segregation Principle (Princípio da Segregação de Interface)
Múltiplas interfaces específicas são melhores do que uma única interface genérica e inflada.
* **Onde foi aplicado:** No arquivo `interfaces.py`, em vez de criarmos uma interface gigante chamada `IServiceLoja` com todos os métodos misturados, criamos três contratos enxutos e isolados: `IServiceDesconto`, `IServicePagamento` e `IServiceNotificacao`. Assim, o serviço de envio de e-mails não é forçado a possuir métodos inúteis referentes a cartão de crédito.

### D - Dependency Inversion Principle (Princípio da Inversão de Dependência)
Módulos de alto nível não devem depender de módulos de baixo nível. Ambos devem depender de abstrações.
* **Onde foi aplicado:** A classe principal `Pedido` não instancia ("fabrica") as suas ferramentas internamente. Em vez de depender de implementações concretas (acoplamento forte), ela exige abstrações. No seu `__init__`, ela pede as interfaces `IServiceDesconto` e `IServiceNotificacao`. No seu método `processar_pedido`, exige a interface `IServicePagamento`. A responsabilidade de escolher e instanciar as ferramentas concretas foi invertida e delegada ao `main.py`.

---

## Como executar

1. Certifique-se de ter o Python 3 instalado na sua máquina.
2. Clone este repositório para o seu ambiente local.
3. Navegue até o diretório raiz do projeto.
4. Execute o arquivo principal pelo terminal:

```bash
python main.py