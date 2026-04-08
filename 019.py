#19. Uma universidade está desenvolvendo um sistema para controlar o acesso de estudantes a um laboratório especializado. Para cada estudante, o sistema deve receber a idade, se possui treinamento prévio para uso do laboratório e se apresentou autorização formal do professor responsável. O processo de entrada deve continuar até que seja informada uma idade igual a 0, indicando o encerramento da triagem. Idades negativas devem ser consideradas inválidas e, nesse caso, o registro deve ser desconsiderado.

#As regras de liberação são as seguintes: estudantes com 18 anos ou mais podem entrar no laboratório se tiverem realizado o treinamento. Estudantes com menos de 18 anos somente podem entrar se tiverem realizado o treinamento e também apresentarem autorização formal. Caso um estudante não atenda aos requisitos, o sistema deve informar que o acesso foi negado. Ao final do processamento, o sistema deve informar quantos estudantes tiveram acesso liberado, quantos tiveram acesso negado e qual foi o percentual de liberações entre os registros válidos. Caso nenhum registro válido tenha sido processado, o sistema deve informar que não há dados suficientes para análise.

#Desenvolva um algoritmo que resolva esse problema e forneça sua implementação em Python.

idade = 1
acessos = 0
negado = 0

while idade != 0:
    idade = int(input("Digite sua idade "))
    if idade == 0:
        print("fim da triagem")
    elif idade < 0:
        print("Dados Inválidos!")
    else:
        treinamento = bool(input("Se tiver treinamento digite algo se N pressione ENTER "))
        if treinamento == False:
            print("Acesso negado!")
            negado += 1
        elif idade >= 18 and treinamento == True:
            print("Acesso liberado!")
            acessos += 1
        else:
            autorizacao = bool(input("Se tiver autorização digite algo se N pressione ENTER "))
            if autorizacao == True:
                print("acesso liberado!")
                acessos += 1
            else:
                print("acesso negado!")
                negado += 1
if acessos == 0 and negado == 0:
    print("Não há dados suficientes para análise")
else:
    porcentagem = (acessos * 100) / (acessos + negado) 
    print(f"{acessos} tiveram acesso ao laboratório e {negado} estudantes tiveram acesso negado a porcentagem de liberação é de {porcentagem}%")
