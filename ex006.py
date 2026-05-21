precos = [50000, 2200, 150, 3000]

referencia = 2500

def verificar_alertas(lista_precos):
    valores_excedentes = []
    for preco in lista_precos:
        if preco > referencia:
            valores_excedentes.append(preco)
    return valores_excedentes

precos_excedentes = verificar_alertas(precos)
print(precos_excedentes)
