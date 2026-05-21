#por padrão, as listas são mutáveis, ou seja, podem ser alteradas depois de criadas
#as listas são criadas usando colchetes [] 
#exemplo de criação de uma lista
minha_lista = [1, 2, 3, 4, 5]
print(minha_lista)

#podemos acessar os elementos da lista usando índices, começando do 0
print(minha_lista[0]) #imprime o primeiro elemento da lista

#podemos modificar os elementos da lista usando índices
minha_lista[0] = 10
print(minha_lista) #imprime a lista modificada

#podemos adicionar elementos à lista usando o método append()
minha_lista.append(6)
print(minha_lista) #imprime a lista com o novo elemento

#podemos remover elementos da lista usando o método remove()
minha_lista.remove(3)
print(minha_lista) #imprime a lista com o elemento removido

#podemos obter o comprimento da lista usando a função len()
print(len(minha_lista)) #imprime o número de elementos na lista

#ordenar a lista usando o método sort()
minha_lista.sort()
print(minha_lista) #imprime a lista ordenada   

#.extend() é um método que permite adicionar os elementos de uma lista a outra lista
outra_lista = [7, 8, 9] 
minha_lista.extend(outra_lista)
print(minha_lista) #imprime a lista com os elementos da outra lista adicionados
