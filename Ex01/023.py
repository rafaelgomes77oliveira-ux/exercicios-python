#23. Considere o código a seguir:

n = 6
i = 0

while i < n:
    if i % 2 == 0:
        n = n - 1
    i += 1

print(i, n)
#código escrito pelo professor

#Determine os valores finais de i e n e explique como a modificação dinâmica de n influencia o número de iterações do loop.

#resposta: ambos no final terão o valor 4. enquanto o n for maior que i o while continua o loop. e quando o i for par diminui em 1 o valor de n fazendo o numero de loops diminuir.
