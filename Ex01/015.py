#15. Uma provedora de nuvem cobra por hora de uso de instâncias de servidor. As regras de faturamento são:
#   • As primeiras 100 horas custam R$ 5,00/hora.
#   • De 101 a 500 horas, o custo cai para R$ 4,00/hora para as horas excedentes.
#   • Acima de 500 horas, o custo cai para R$ 2,50/hora para as horas excedentes.
#O usuário deve inserir a quantidade de horas consumidas por um cliente. O programa deve calcular o valor total da fatura.

horas = int(input("digite quantas horas de uso da nuvem "))

if horas <= 100:
    valor = horas * 5
elif horas > 100 and horas <= 500:
    valor = ((horas - 100) * 4) + 500
else:
    valor = ((horas - 500) * 2.5) + 2100
print(valor)