#9. Considere a série:
#S = (1*1)/1! + ((1+2)*(1*2))/2! + ((1+2+3)*(1*2*3))/3! + ((1+2+3+4)*(1*2*3*4))/4!
#Escreva um programa que leia um valor inteiro n e calcule os n primeiros termos dessa série e sua soma final.

n = int(input("digite um numero "))
Valor = 0
Valor2 = 1
S = 0

for i in range(1, n + 1):
    Valor += i
    Valor2 *= i
    superior = Valor * Valor2
    S += superior/Valor2
print(f"Valor = {Valor} \nValor2 = {Valor2} \nsuperior = {superior}")
print(S)
    