#14. Você está desenvolvendo um módulo de RH para uma empresa de tecnologia. O sistema deve gerenciar a escala de trabalho de uma equipe de 7 engenheiros. Cada engenheiro tem um ID de 1 a 7. Para distribuir os dias de plantão, a empresa decidiu que engenheiros com ID par não podem fazer plantão em dias ímpares do mês, e engenheiros com ID ímpar não podem fazer plantão em dias pares.

#Escreva um programa que receba o dia do mês (1 a 30) e, em seguida, peça ao usuário para digitar o ID do engenheiro que deseja escalar. O programa deve validar se a escala é permitida segundo a regra acima e exibir "Escala Confirmada" ou "Funcionário fora da escala".

Dia = int(input("Digite o dia "))
Id = int(input("Digite seu ID "))

if (Dia >= 1 and Dia <= 30):
    if Id >= 1 and Id <= 7:
        if Dia % 2 == 0:
            if Id % 2 == 0:
                print("Escala confirmada.")
            else:
                print("Funcionário fora da escala.")
        if Dia % 2 != 0:
            if Id % 2 != 0:
                print("Escala confirmada.")
            else:
                print("Funcionário fora da escala.")
    else:
        print("Id inválido")
else:
    print("Dia inválido")