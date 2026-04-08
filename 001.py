#1. Peça um número inteiro positivo ao usuário e determine se ele é primo utilizando while.

numero = int(input("escreva um numero "))

if numero <= 1:
    print("Não é primo")
else:
    divisor = 2
    primo = True

    while divisor < numero:
        if numero % divisor == 0:
            primo = False
            break
        divisor += 1

    if primo:
        print("É primo")
    else:
        print("Não é primo")