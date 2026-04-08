#17. Analise o trecho de código abaixo, que simula o cálculo de bônus de produtividade de uma pequena equipe de 4 funcionários, e responda:

# •Qual será o valor final impresso das variáveis soma_bonus e total_passos?        resposta: soma_bonus = 220 and total_passos = 4

# •Como a estrutura condicional impacta o resultado final da variável soma_bonus?
#resposta: a estrutura condicional escala o valor assim que a variável ponto ultrapassa o valor da variável limite_produtividade.

soma_bonus = 0
total_passos = 0
limite_produtividade = 50

for i in range(4):
    print("Analisando funcionario...")

    pontos = (i + 1) * 20
    total_passos = total_passos + 1

    if pontos > limite_produtividade:
        soma_bonus = soma_bonus + 100
    else:
        soma_bonus = soma_bonus + 10
print(f"{soma_bonus} and {total_passos}")
# Código feito pelo professor