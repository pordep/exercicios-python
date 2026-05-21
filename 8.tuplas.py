lista_vendas = [1000, 800, 500]
tupla_vendas = (1000, 800, 500)

# tuplas são imutáveis

def calcular_bonus(lista_vendas):
    bonus1 = 2 * len(lista_vendas)
    bonus2 = 0.01 * sum(lista_vendas)
    return round(bonus1, 2), round(bonus2, 2)

vendas = [1000, 290, 500, 400]

resultado = calcular_bonus(vendas)
print(resultado)