#16. Uma cooperativa de agricultores possui um silo central com capacidade limitada de quilos de sementes para distribuir entre seus associados. Você deve criar um programa que registre as retiradas de sementes até que o estoque se esgote ou até que não haja sementes suficientes para atender a um pedido específico. O programa deve solicitar ao usuário a capacidade máxima do silo e o peso desejado por cada agricultor da fila. Se o valor solicitado for maior do que o que resta no silo, o sistema deve exibir uma mensagem informando que o pedido não pode ser atendido por falta de estoque e encerrar as operações do dia. Caso contrário, ele subtrai o valor do total e continua pedindo o próximo pedido. Ao final, o programa deve exibir o total de quilos distribuídos e quantos agricultores conseguiram retirar sementes com sucesso.

silo = int(input("digite a capacidade do siló "))
contador = 0
retirado = 0

while silo > 0:
    retirada = int(input("digite a quantidade da retirada "))
    if retirada <= silo:
        silo -= retirada
        contador += 1
        retirado += retirada
    else:
        silo = 0
        print("Falha na retirada")
print(f"Total de {retirado} quilos distribuídos e {contador} agricultores atendidos")