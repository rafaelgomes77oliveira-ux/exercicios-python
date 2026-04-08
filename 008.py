#8. Considere a série:
#S = 1/(2*1) + (1*3)/(2²*2) + (1*3*5)/(2³*3) + (1*3*5*7)/(2⁴*4) + ...
#Escreva um programa que leia um valor inteiro n e calcule os n primeiros termos dessa série e sua soma final.
n = int(input("digite um numero "))
Valor = 1
S = 0

for i in range(1, n + 1):
    Valor *=  ((i * 2) - 1)
    termo = Valor /((2 ** i) * i)
    S += termo
print(S)