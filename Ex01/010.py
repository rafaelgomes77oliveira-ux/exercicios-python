#Peça ao usuário que informe uma sequência de números inteiros. A leitura deve ser encerrada quando o valor 0 for digitado (o valor 0 não deve ser considerado na sequência).
#Um trecho da sequência é considerado crescente consecutivo quando cada número é estritamente maior que o anterior. Desenvolva um programa que determine o maior tamanho de um trecho crescente consecutivo presente na sequência informada.
#Exemplo:
#Entrada: 3, 5, 7, 2, 4, 6, 8, 1, 0
#Saída: 4
#(Referente ao trecho: 2, 4, 6, 8)

entrada = int(input("digite um número "))
sequencia = 0
contador = 0
anterior = 0

while entrada != 0:
    if anterior < entrada:
        contador += 1
        if sequencia < contador:
            sequencia = contador
    else:
        contador = 1
    anterior = entrada
    print(f"sequencia = {sequencia}\n contador = {contador}\n anterior = {anterior}")
    entrada = int(input("digite um número "))
print(f"A maior sequência foi {sequencia}")