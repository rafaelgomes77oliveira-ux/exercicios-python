number = int(input("digite um numero diferente de  zero "))
total = 0
quant = 0

while number != 0:
    total += number
    quant += 1
    number = int(input("digite um numero diferente de  zero "))
media = total / quant
print(f"o total somado é {total} e a média é {media}")
    