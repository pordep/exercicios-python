transacoes = [120.50, 450.00, 89.90, 230.15]

def calcular_media(valores):
    soma = 0
    for valor in valores:
        soma+= valor
        media = soma / len(valores)
    return round(media, 2)

media_transacoes = calcular_media(transacoes)
print(media_transacoes)
