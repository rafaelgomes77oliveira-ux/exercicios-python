#6. Crie um jogo em que o usuário escolhe par ou ímpar, informa um número e joga contra o computador (que gera um número aleatório). O programa deve mostrar o resultado da soma, identificar se é par ou ímpar e informar o vencedor. O jogo deve se repetir até o usuário desejar sair.

numero = 7
jogar = True

while jogar == True:
    UserValue = int(input("digite um numero "))
    ParImpar = int(input("digite 1 para impar e 0 para par "))
    resultado = (UserValue + numero) % 2
    if resultado == ParImpar:
        print("Vc ganhou")
    else:
        print("Vc perdeu")
    jogar = bool(input("se quiser jogar digite algo, se não  apenas aperte enter "))
    numero = (numero * 11 + 3) % 100
print("Fim de jogo")

