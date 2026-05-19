#22. Uma empresa de segurança digital está testando um mecanismo simples de validação de senhas criadas por seus usuários. O sistema deve receber sucessivas senhas digitadas, encerrando a execução quando o usuário informar a palavra “encerrar”. Cada senha deve ser analisada individualmente. Uma senha será considerada válida apenas se possuir pelo menos 8 caracteres, contiver pelo menos um número e não contiver espaços em branco. Senhas vazias ou compostas apenas por espaços devem ser tratadas como  inválidas.
#Para cada senha informada, o sistema deve indicar se ela é válida ou inválida. Ao final, o sistema deve informar quantas senhas válidas foram registradas, quantas senhas inválidas foram registradas e qual foi a maior senha válida digitada, em termos de número de caracteres. Caso nenhuma senha válida tenha sido informada, o sistema deve deixar isso explícito. O desafio desse problema está em perceber que a validação não depende apenas do tamanho da string, mas da análise de suas características internas, exigindo uma varredura caractere a caractere. Desenvolva um algoritmo que resolva esse problema e forneça sua implementação em Python.

validas = 0
invalidas = 0

maior_senha = ""
maior_tamanho = 0

while True:
    senha = input("Digite a senha: ")

    if senha == "encerrar":
        break

    tamanho = 0
    tem_numero = False
    tem_espaco = False
    so_espaco = True

    for c in senha:
        tamanho += 1

        if c >= '0' and c <= '9':
            tem_numero = True

        if c == ' ':
            tem_espaco = True
        else:
            so_espaco = False

    if tamanho >= 8 and tem_numero and not tem_espaco and not so_espaco:
        print("Senha válida\n")
        validas += 1

        if tamanho > maior_tamanho:
            maior_tamanho = tamanho
            maior_senha = senha
    else:
        print("Senha inválida\n")
        invalidas += 1

print("Resumo:")
print("Senhas válidas:", validas)
print("Senhas inválidas:", invalidas)











