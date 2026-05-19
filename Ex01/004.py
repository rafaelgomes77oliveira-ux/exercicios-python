#4. Peça um valor inteiro positivo ao usuário e determine quantas cédulas de R$100, R$50, R$20, R$10, R$5 e R$1 são necessárias para formar esse valor, utilizando estruturas de repetição.

valor = int(input("digite um valor "))
valor1 = valor
ced100 = 0
ced50 = 0
ced20 = 0
ced10 = 0
ced5 = 0
ced1 = 0

while valor >= 100:
    valor -= 100
    ced100 += 1

while valor >= 50:
    valor -= 50
    ced50 += 1

while valor >= 20:
    valor -= 20
    ced20 += 1

while valor >= 10:
    valor -= 10
    ced10 += 1

while valor >= 5:
    valor -= 5
    ced5 += 1

while valor >= 1:
    valor -= 1
    ced1 += 1

print(f"vc vai precisar de {ced100} cedulas de 100, {ced50} de 50, {ced20} de 20, {ced10} de 10, {ced5} de 5 e {ced1} de 1 para cobrir {valor1}")