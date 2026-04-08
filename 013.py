#13. Fernanda, Francisca e Flávia são três irmãs. Sabe-se que Fernanda nasceu antes de Francisca e Flávia nasceu depois de Francisca. Faça um programa que leia três números inteiros correspondentes às idades das irmãs (em qualquer ordem) e imprima a idade de Francisca.

idade1 = int(input("digite a idade 1 "))
idade2 = int(input("digite a idade 2 "))
idade3 = int(input("digite a idade 3 "))

if (idade1 > idade2 and idade1 < idade3) or (idade1 > idade3 and idade1 < idade2):
    print(f"A idade de francisca é {idade1}")
elif (idade2 > idade1 and idade2 < idade3) or (idade2 > idade3 and idade2 < idade1):
    print(f"A idade de francisca é {idade2}")
else:
    print(f"A idade de francisca é {idade3}")