#11. Peça ao usuário que informe uma sequência de números inteiros. A leitura deve ser encerrada quando o valor 0 for digitado (o valor 0 não deve ser considerado na sequência).
#Um padrão é identificado quando ocorre uma sequência de pelo menos três números consecutivos iguais.
#Desenvolva um programa que verifique se existe esse padrão na sequência informada.
#Exemplos:
#Entrada: 1, 2, 2, 2, 3, 0
#Saída: Existe padrão
#Entrada: 1, 2, 2, 3, 0
#Saída: Não existe padrão

entrada = int(input("digite um número "))
anterior = entrada
contador = 0
padrao = False

while entrada != 0:
    if anterior == entrada:
        contador += 1
        if contador == 3:
            padrao = True
    else:
        contador = 1
    entrada = int(input("digite um número "))
if padrao == True: 
    print("Existe padrão")
else:
    print("Não existe padrão")
