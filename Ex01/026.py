#26. Considere o código a seguir:
maior = 0
n = int(input())

while n != 0:
    if n > maior:
        maior = n
    n = int(input())

print(maior)
#Código escrito pelo professor

#Determine se o algoritmo está correto para todos os casos, apresente um contraexemplo, corrija o algoritmo e explique por que a versão corrigida é adequada.

#resposta: O algoritmo falha se for digitado um número negativo em n, no código abaixo sugeri uma correção.

n = int(input())

maior = n  

while n != 0:
    if n > maior:
        maior = n
    n = int(input())

print(maior)
