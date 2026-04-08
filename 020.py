#20. Uma pequena distribuidora deseja monitorar a situação do estoque de seus produtos ao final de um inventário. Para cada produto, o sistema deve receber o nome do item, a quantidade atualmente disponível em estoque e a quantidade mínima ideal para funcionamento normal da empresa. O processo deve continuar até que o usuário informe a palavra “fim” como nome do produto. Quantidades negativas devem ser consideradas inválidas, e qualquer produto com dado inválido deve ser completamente ignorado.

#Para cada produto válido, o sistema deve classificar sua situação da seguinte forma: “estoque crítico” quando a quantidade disponível for menor que 50% da quantidade mínima ideal, “estoque baixo” quando a quantidade disponível for menor que a quantidade mínima ideal, mas ainda não estiver em situação crítica, e “estoque adequado” quando a quantidade disponível for maior ou igual à quantidade mínima. Além de exibir a classificação de cada produto, o sistema deve, ao final, informar quantos produtos ficaram em situação crítica, quantos ficaram com estoque baixo e quantos estavam adequados. Também deve informar o nome do produto com maior diferença positiva entre estoque disponível e estoque mínimo, considerando apenas produtos válidos. Caso nenhum produto válido tenha sido processado, o sistema deve informar essa situação explicitamente.

#Desenvolva um algoritmo que resolva esse problema e forneça sua implementação em Python.

nome =""
critico = 0
baixo = 0
adequado = 0
diferenca = 0

while nome != "fim":
    nome = str(input("Digite o nome do produto "))
    if nome == "fim":
        print("fim do programa!")
    else:
        minimo = int(input("digite o minimo recomendado de estoque "))
        quantidade = int(input("digite a quantidade em estoque "))
        if quantidade < 0 or minimo < 0:
            print("Valor inválido")
        elif quantidade < (minimo/2):
            critico += 1
        elif quantidade < minimo and quantidade >= (minimo/2):
            baixo += 1
        else:
            adequado += 1
        if (quantidade - minimo) > diferenca and (quantidade >= 0 and minimo > 0):
            maior_nome = nome
            diferença = (quantidade - minimo)
            print("adicionado como o com maior sobra!")
        else:
            print("adicionado!")
total = critico + baixo + adequado
if total == 0:
    print("Sem produtos válidos")
else:
    print(f"Total de produtos = {total}")
    print(f"Críticos = {critico}")
    print(f"baixos = {baixo}")
    print(f"adequados = {adequado}")
    print(f"O seu produto com mais sobra no estoque é {maior_nome}, sobrando {diferença}")