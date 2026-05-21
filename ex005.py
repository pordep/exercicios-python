lista_precos = [10000, 5000, 900, 1000, 750]

def calcular_imposto(lista_valores):
    imposto_total = 0
    for preco in lista_valores:
        if preco > 1000:
            taxa = 0.15
        else:
            taxa = 0.10
        imposto = preco * taxa
        imposto_total += imposto
    return imposto_total

imposto_lista1 = calcular_imposto(lista_precos)

lista2_precos = [500, 700, 9000, 1200]
imposto_lista2 = calcular_imposto(lista2_precos)

print(imposto_lista1, imposto_lista2)