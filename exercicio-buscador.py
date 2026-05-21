dic_produtos = {"iphone": 5000, "ipad": 3000, "macbook": 10000, "airpods": 2000, "apple watch": 4000}

while True:
    produto_buscado = input("Digite o nome do produto (ou 'sair' para encerrar): ").lower().strip()
    
    if produto_buscado == "sair":
        break
    if produto_buscado in dic_produtos:
        preco = dic_produtos[produto_buscado]
        print(f"O preço do {produto_buscado} é R${preco}.")
    else:
        print(f"O produto {produto_buscado} não foi encontrado.")
