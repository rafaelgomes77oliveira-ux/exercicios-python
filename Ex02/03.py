#Crie um programa que leia 20 números inteiros e os armazene em uma lista. Crie uma função eliminar_duplicatas(lista) que retorne uma nova lista contendo os mesmos elementos, mas mantendo apenas a primeira ocorrência de cada número (preservando a ordem original). Observação: Não utilize conjuntos (sets) para resolver a questão.
def eliminar_duplicatas(lista):
    conjunto = []
    for numero in lista:
        if numero not in conjunto:
            conjunto.append(numero)
    print(conjunto)

lista = []
for i in range(20):
    numero = int(input("digite um número "))
    lista.append(numero)
print(lista)

    
eliminar_duplicatas(lista)


        
