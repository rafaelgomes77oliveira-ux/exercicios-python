#27. Projete um algoritmo que leia números inteiros positivos, rejeite valores inválidos, pare quando o usuário digitar zero e informe quantidade, média, maior e menor valor. Descreva invariantes do algoritmo, o fluxo lógico da solução, identifique casos críticos e implemente.

quantidade = 0
soma = 0

maior = 0
menor = 0

while True:
    n = int(input("Digite um número: "))

    if n == 0:
        break

    if n < 0:
        print("Valor inválido")
        continue

    if quantidade == 0:
        maior = n
        menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n

    soma += n
    quantidade += 1

if quantidade == 0:
    print("Nenhum valor válido foi informado.")
else:
    media = soma / quantidade

    print("Quantidade:", quantidade)
    print("Média:", media)
    print("Maior:", maior)
    print("Menor:", menor)
