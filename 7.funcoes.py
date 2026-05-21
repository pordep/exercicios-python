lista_precos = [1500, 1000, 800, 2000]
lista_valores = []

def calcular_imposto():
    for preco in lista_precos:
        if preco > 1000:
            imposto = 1.15
        else:
            imposto = 1.10
        valor = preco * imposto
        lista_valores.append(round(valor, 2))

calcular_imposto()
print(lista_valores)
