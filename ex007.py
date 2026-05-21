clientes = ["PEDRO", "maria", "JOÃO ANTÔNIO"]

def gerar_mensagens(lista_nomes):
    for nome in lista_nomes:
        nome = nome.title()
        print(f"Olá, {nome}! Notamos um novo acesso em sua conta BB.")

gerar_mensagens(clientes)