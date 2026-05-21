faturamento = 10000
custo = 5000
lucro = faturamento - custo

if lucro >=0:
    print(f"O lucro é de R${lucro}!")
else:
    print(f"O prejuízo é de R${lucro}!")

meta_empresa = 150000
meta_funcionario = 12000
vendas_funcionario = 13000

if vendas_funcionario >= meta_funcionario and meta_empresa >= 150000:
    print("Parabéns, você atingiu a meta e a empresa também!")
    bonus = 2000
elif vendas_funcionario >= meta_funcionario or meta_empresa >= 150000:
    print("Parabéns, você atingiu a meta!")
    bonus = 1000
else:
    print("Infelizmente, você não atingiu a meta.")
    bonus = 0

print(f"Seu bônus é de R${bonus}.")