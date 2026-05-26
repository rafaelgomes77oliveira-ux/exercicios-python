#5. Uma provedora de nuvem cobra por hora de uso de instâncias de servidor. Crie uma função calcular_fatura(horas) que aplique as seguintes regras: as primeiras 100 horas custam R$ 5,00/hora; de 101 a 500 horas, o custo cai para R$ 4,00/hora para as horas excedentes; acima de 500 horas, o custo cai para R$ 2,50/hora para as horas excedentes. Faça um programa que leia o ID do cliente e horas consumidas até que o ID seja 0. Imprima a fatura de cada cliente e o faturamento total da empresa

def calcular_fatura(horas):
    total = 0
    if horas <= 100:
        total += horas * 5
    elif horas <= 500:
        total += (horas - 100)*4 + 500
    else:
        total += (horas - 500)*2.5 + 2100
    print(total)
calcular_fatura(int(input()))

