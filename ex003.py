conta_bancaria = {"id": 1, "cliente": "Pedro", "saldo": 10000}

deposito = float(input("Digite o Valor do depósito: "))
conta_bancaria["saldo"] += deposito

print(conta_bancaria)