#18. Um sistema deve classificar o embarque de passageiros com base em prioridade, classe (econômica ou executiva), categoria (Comum, Prata, Ouro) e condição de atraso.

#As regras de embarque devem seguir uma hierarquia clara de prioridade. Passageiros que estão atrasados sempre embarcam por último, independentemente de qualquer outra condição. Entre os demais, aqueles que possuem prioridade (como idosos, gestantes ou pessoas com necessidades especiais) embarcam primeiro. Em seguida, embarcam os passageiros da classe executiva. Depois disso, são chamados os passageiros da classe econômica, respeitando a ordem de suas categorias de fide-lidade: primeiro os da categoria Ouro, depois os da categoria Prata e, por fim, os da categoria Comum.

#Faça um programa que leia essas informações e determine o grupo de embarque do passageiro.

atrasado = bool(input("Se estiver atrasado digite algo se N pressione ENTER "))

if atrasado == True:
    print("passageiro embarca por último (atrasado)")
else:
    priori = bool(input("Se possui prioridade digite algo se N pressione ENTER "))
    if priori == True:
        print("passageiro embarca primeiro (prioritário)")
    else:
        executivo = bool(input("Se for executivo digite algo se N pressione ENTER "))
        if executivo == True:
            print("passageiro de prioridade 2 de embarque (executivo)")
        else:
            Classe = int(input("digite: 1=ouro 2=prata e 3=Comum "))
            if Classe == 1:
                print("Passageiro de prioridade 3 de embarque (Ouro)")
            elif Classe == 2:
                print("Passageiro de prioridade 4 de embarque (Prata)")
            else:
                print("Passageiro de prioridade 5 de embarque (comum)")

