#3. Peça ao usuário um número binário (por exemplo: 1101), e converta-o para decimal utilizando um while.

binario = int(input("escreva um numero binario"))

decimal = 0
potencia = 0

while binario > 0:
    digito = binario % 10          # pega o último dígito
    decimal += digito * (2 ** potencia)
    potencia += 1
    binario //= 10                 # remove o último dígito

print(decimal)