#28. Considere o código a seguir:

contador = 0
soma = 0

for i in range(5):
    n = int(input())

    if n >= 0:
        soma += n
        contador += 1

media = soma / contador
print(media)
#código escrito pelo professor

#Analise se o programa pode falhar, em quais condições isso ocorre, classifique o tipo de erro e proponha uma correção.

#resposta: o programa funicona com numeros naturais, mas se for digitado um numero negativo o programa falha como tem uma condição do numero ser maior ou igual a zero acredito que essa seja finalidade do programa mesmo então ele funciona.
