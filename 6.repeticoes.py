lista_precos = [1500, 1000, 800, 2000, 500]

#taxa_imposto = 0.1

#for preco in lista_precos:
 #   imposto = preco * taxa_imposto
  #  print(f"O preço do produto: R${preco}, imposto: R${imposto}.")
total_imposto = 0
for preco in lista_precos:
    if preco <= 1000:
        taxa_imposto = 0.10
    else:
        taxa_imposto = 0.15
    imposto = preco * taxa_imposto
    total_imposto += imposto
    print(f"O preço do produto: R${preco}, imposto: R${imposto}.")
print(f"Total de imposto: R${total_imposto}.")
