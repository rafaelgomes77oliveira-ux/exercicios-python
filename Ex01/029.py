#29. Você está programando a lógica de segurança de um drone de entregas. Enquanto o equipamento está em trânsito para entrega, o sistema receberá todos os dados do usuário e exibirá as mensagens de alerta na tela de saída. O drone só tem permissão para decolar se passar por uma sequência de verificações de sensores que consomem bateria. O drone inicia com uma carga de bateria informada pelo operador. O processo de decolagem consiste em 5 etapas de checagem. Em cada etapa, o programa gera um consumo fixo de 1,7% da bateria total inicial. Além disso, em cada etapa,  o programa recebe do sensor de vento a velocidade do vento no momento atual (em km/h). Se, em qualquer uma das 5 etapas, a velocidade do vento for superior a 30 km/h, o drone deve cancelar a decolagem imediatamente por segurança. Caso a bateria caia abaixo de 10% durante qualquer momento das checagens, o processo também deve ser interrompido com o alerta "Bateria Insuficiente". O programa deve informar ao final se a decolagem foi "Autorizada", "Cancelada por Vento Forte" ou "Abortada por Bateria", indicando em qual etapa o problema ocorreu e o nível final de carga.

bateria_inicial = float(input("Bateria inicial (%): "))
bateria_atual = bateria_inicial

consumo_por_etapa = 1.7 * bateria_inicial / 100

etapa = 1
status = "Autorizada"

while etapa <= 5:
    vento = float(input("Velocidade do vento (km/h): "))

    if vento > 30:
        status = "Cancelada por Vento Forte"
        break

    bateria_atual -= consumo_por_etapa

    if bateria_atual < 10:
        status = "Abortada por Bateria"
        break
    etapa += 1

if status == "Autorizada":
    print("Decolagem Autorizada")
    print("Carga final:", bateria_atual)
else:
    print(status)
    print("Problema na etapa:", etapa)
    print("Carga final:", bateria_atual)