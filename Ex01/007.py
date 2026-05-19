#7. Considere a série:
#S = 2/1² + 2*3/2² + 2*3*4/3² + 2*3*4*5/4² + ...
#Escreva um programa que leia um valor inteiro n e calcule os n primeiros termos dessa série e sua soma final. Observação: o numerador de cada termo é formado por um produtório sequencial começando em 2, e o denominador é o quadrado da posição do termo.
n = int(input("Digite o valor "))
valor = 1
S = 0

for i in range(1, n + 1):
    valor *= (i + 1)
    termo = valor / (i ** 2)
    S += termo
print(f"total = {S}")

