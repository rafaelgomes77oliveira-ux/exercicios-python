#21. Uma empresa de logística deseja criar um sistema para analisar o desempenho di-ário de seus entregadores. Para cada entrega realizada, o sistema deve receber o tempo previsto para conclusão e o tempo efetivamente gasto, ambos em minutos. O processo deve continuar até que o tempo previsto informado seja igual a 0. Tempos negativos ou tempos efetivos iguais a 0 devem ser considerados inválidos e devem ser desconsiderados do processamento.

#Uma entrega deve ser classificada como “adiantada” quando o tempo efetivo for menor que o previsto, “no prazo” quando os dois tempos forem iguais, e “atrasada” quando o tempo efetivo for maior que o previsto. Ao final do processamento, o sistema deve informar a quantidade de entregas adiantadas, no prazo e atrasadas, além do atraso médio entre as entregas classificadas como atrasadas. Caso não exista nenhuma entrega atrasada, o sistema deve informar que não há atraso médio a calcular. Como armadilha adicional, observe que uma entrega muito adiantada não deve influenciar o cálculo do atraso médio, pois esse cálculo deve considerar apenas os casos em que houve atraso real.

#Desenvolva um algoritmo que resolva esse problema e forneça sua implementação em Python.

previsto = None
adiantado = 0
in_time = 0
atrasado = 0
total_atrasos = 0

while previsto != 0:
    previsto = int(input("Digite o tempo previsto para entrega "))
    if previsto <= 0:
        print("previsão inválida")
    else:
        gasto = int(input("Digite o tempo gasto "))
        if gasto <= 0:[
            print("Tempo gasto inválido")]
        else:
            if previsto > gasto:
                print("entregue adiantado")
                adiantado += 1
            elif previsto == gasto:
                print("Entregue no tempo previsto")
                in_time += 1
            else:
                print("Entrega atrasada")
                atrasado += 1
                total_atrasos += (gasto - previsto)
total_entregas = adiantado + in_time + atrasado
atraso_medio = total_atrasos/atrasado
if atraso_medio <= 0:
    print(f"total de entregas = {total_entregas}\nentregas adiantadas = {adiantado}\nentregas no prazo = {in_time}\nentregas atrasadas = {atrasado}\nNão há atraso para calcular")
else:
    print(f"total de entregas = {total_entregas}\nentregas adiantadas = {adiantado}\nentregas no prazo = {in_time}\nentregas atrasadas = {atrasado}\nAtraso médio de {atraso_medio} minutos")

            











