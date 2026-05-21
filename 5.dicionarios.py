dic_produtos = {"iphone": 5000, "ipad": 7000, "airpods": 2000}

# Pegar um item do dicionário
print(dic_produtos["iphone"])

# Adicionar um item ao dicionário e atualizar um item do dicionário
dic_produtos["macbook"] = 12000
dic_produtos["ipad"] = 7500
dic_produtos["iphone"] = dic_produtos["iphone"] * 1.1
print(dic_produtos)

# Remover um item do dicionário
item_removido = dic_produtos.pop("airpods")
print(dic_produtos)
print(f"Item removido: {item_removido}")

# Verificar se um item existe no dicionário
print("macbook" in dic_produtos)  # True
print("airpods" in dic_produtos)  # False

