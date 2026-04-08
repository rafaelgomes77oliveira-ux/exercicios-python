#5. Faça um programa de um jogo de adivinhação. O programa deve gerar um número aleatório entre 1 e 10. O usuário deve informar palpites, e o programa deve indicar se o número correto é maior ou menor. O jogo continua até que o usuário acerte.
numero = 7
chute = int(input("digite seu chute "))

while numero != chute:
    print(f"errrrrroooou! era {numero}")
    numero = (numero * 11 + 3) % 100
    chute = int(input("digite seu chute "))
print(f"acertou era {numero}")
