sujos = ["R$ 1.500,50", "R$ 800,00", "R$ 2.300,21"]

def limpar_dados(sujos):
    limpos = []
    for valor in sujos:
        valor = valor.replace("R$", "")
        valor = valor.replace(".", "")
        valor = valor.replace(",", ".")
        limpos.append(float(valor))
    print(limpos)

limpar_dados(sujos)