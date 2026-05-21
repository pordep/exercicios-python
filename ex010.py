clientes = {"Pedro": 10000, "Maria": 2500, "João": 6000, "Ana": 1200}

def classificar_cliente(clientes):
    vips = []
    comuns = []
    for nome, saldo in clientes.items():
        if saldo < 5000:
            comuns.append(nome)
        else:
            vips.append(nome)
    clientes_separados = {"vips": vips, "comuns": comuns}
    print(clientes_separados)

classificar_cliente(clientes)