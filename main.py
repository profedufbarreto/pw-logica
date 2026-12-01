estoque = {
    "Notebook": {"preco": 3000.0, "quantidade": 5},
    "Mouse": {"preco": 50.0, "quantidade": 20},
    "Teclado": {"preco": 150.0, "quantidade": 0},
}

def mostrar_produto(nome):
    produto = estoque.get(nome)
    if produto is None:
        print(f"{nome} não encontrado!")
        return
    print(f"{nome}: R$ {produto['preco']:.2f} | Qtd: {produto['quantidade']}")

def valor_total_estoque():
    total = 0
    for dados in estoque.values():
        total += dados["preco"] * dados["quantidade"]
    return total

mostrar_produto("Mouse")
mostrar_produto("Monitor")
print(f"Valor total em estoque: R$ {valor_total_estoque():.2f}")