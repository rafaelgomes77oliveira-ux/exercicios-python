#2. Peça uma base e um expoente inteiro não negativo ao usuário e calcule a potência manualmente, sem usar operador de exponenciação, utilizando um for.

base = int(input("Digite a base "))
expoente = int(input("Digite o expoente "))
valor = 1

for i in range(expoente):
    valor = valor * base
print(valor)