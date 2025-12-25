#COMPRAS
produtos = []

def Registro(produtos):

    lista_produto = [
        {"Nome": "Arroz", "Preco": 20},
        {"Nome": "Feijão", "Preco": 8.50},
        {"Nome": "Macarrão", "Preco": 6.75},
        {"Nome": "Carne", "Preco": 42.90},
        {"Nome": "Cerveja", "Preco": 5},
    ]

    print("-" * 25)
    print("Registro de produto")
    print("-" * 25)
    #nome do produto
    print("Produtos:")
    for p, a in enumerate(lista_produto, start=1):
        print(f"{p} | {a['Nome']} R${a['Preco']: .2f}")

    print("0 | para sair.")
    

    while True:
        try:
            produto_esc = int(input("Que produto você quer comprar? "))
            
            if produto_esc == 0:
                break

            if 1 <= produto_esc <= len(lista_produto):
                prod = lista_produto[produto_esc - 1]
                print(f"Produto adicionado ao carrinho!")
                produtos.append(prod)
            else:
                print("Produto não encontrado.")
        except ValueError:
            print("Entrada invalida.")

def Listar(produtos):
    print("-" * 25)
    print("Carrinho de produtos")
    print("-" * 25)

    if not produtos:
        print("Nenhum produto no carrinho.")

    for l, s in enumerate(produtos, start=1):
        print(f"Produto {l} | {s['Nome']} R${s['Preco']: .2f}")

def Pagamento(produtos):
    print("-" * 25)
    print("Pagamento")
    print("-" * 25)


    if not produtos:
        print("Carrinho vazio.")
        return

    soma_total = sum(p['Preco'] for p in produtos)
    print(f"Sua compra deu o total de R${soma_total: .2f}")
    #receber pagamamento
    dindin = 0.0
    while dindin < soma_total:
        try:
            valor = float(input("Coloque seu pagamento: R$"))

            if valor <= 0:
                print("O valor tem que ser maior que R$0")
                continue

            dindin += valor
            falta = soma_total - dindin

            if falta > 0:
                print(f"Falta R${falta: .2f}")
        except ValueError:
            print("Digite apenas numeros")

    troco = soma_total - dindin
    print("Pagamento concluido")
    print(f"Seu troco é {troco: .2f}")
    produtos.clear()

def Remover(produtos):
    print("-" * 25)
    print("Remoção de compra")
    print("-" * 25)

    if not produtos:
        print("Nenhum produto no carrinho.")

    for l, s in enumerate(produtos, start=1):
        print(f"Produto {l} | {s['Nome']} R${s['Preco']: .2f}")

    while True:
        try:
            prod_remove = int(input("Que item deseja remover? ou digite 0 para sair "))

            if prod_remove == 0:
                break

            if 1 <= prod_remove <= len(produtos):
                del produtos[prod_remove - 1]
                print("Item removido do carrinho!")
            else:
                print("Produto não encontrado")
        except ValueError:
            print("Entrada invalida")


opcoes = {
    1: lambda: Registro(produtos),
    2: lambda: Listar(produtos),
    3: lambda: Pagamento(produtos),
    4: lambda: Remover(produtos)
}

while True:
    print("-" * 25)
    print("[ 1 ] Registrar produto.")
    print("[ 2 ] Listar produtos.")
    print("[ 3 ] Pagamento.")
    print("[ 4 ] Remover compra.")
    print("[ 5 ] Sair.")
    print("-" * 25)
    
    #opções
    while True:
        try:
            opcao = int(input("Que opção você deseja?\n"))

            if opcao in [1, 2, 3, 4, 5, 6]:
                break
            else:
                print("Opção inexistente.")
        except ValueError:
            print("Entrada invalida, apenas números")

    if opcao == 5:
        break
    
    acc = opcoes.get(opcao)

    if acc:
        acc()
    else:
        print("Invalido")

print("Obrigado pela preferencia! :)")