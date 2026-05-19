#12. Peça ao usuário um número inteiro positivo N.
#Desenvolva um programa que imprima uma sequência de linhas formando uma escada numérica crescente, iniciando em 1 e indo até N, de forma que cada linha contenha os números de 1 até o valor da linha.
n = int(input("digite um numero "))
serie = 0

for i in range(1, (n*2)):
    if i < (n+1):
        serie *= 10
        serie += i
    else:
        serie = serie//10
    print(serie)