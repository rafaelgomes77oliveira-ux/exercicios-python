#Você está desenvolvendo o módulo de segurança de um aplicativo financeiro. Durante o cadastro, o sistema pede ao usuário que crie uma senha. Crie uma função validar_senha(senha) que verifique se a senha é segura. Uma senha é válida se: tiver pelo menos 8 caracteres, contiver pelo menos um número, contiver pelo menos uma letra maiúscula e não contiver espaços. O programa principal deve ler senhas repetidamente até que o usuário digite "sair", imprimindo "Válida" ou "Inválida" para cada tentativa, e ao final informar a porcentagem de senhas válidas testadas.

def validar_senha(senha):
    while senha != "sair":
        caracteres = len(senha)
        letra = False
        numero = False
        invalida = False
        if caracteres >= 8:
            for i in senha:
                if i == " ":
                    invalida = True
                    break
                if i.isupper():
                    letra = True
                if i.isdigit():
                    numero = True
        if not invalida and letra and numero:
            print("Válida")
        else:
            print("inválida")
        print(f"{letra}, {numero}, {invalida}")
        senha = input("digite a senha ")
        
    print("Fim do programa")
          
validar_senha("Rafael01")
