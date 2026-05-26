#Um mapa de jogo é representado por uma matriz J de dimensão N ×M onde cada célula possui uma pontuação. O jogador começa em J[0][0] e só pode se mover para a direita ou para baixo. Escreva uma função que calcule a maior pontuação possível que o jogador pode coletar ao chegar em J[N −1][M −1].

def jogo_ruim(j):
    N = len(j)
    M = len(j[0])
    LugarN = 0
    LugarM = 0
    Total = j[0][0]
    while LugarN < N - 1 or LugarM < M - 1:
        if LugarN == N - 1:
             LugarM += 1
             Total += j[LugarN][LugarM]
             continue
        if LugarM == M - 1:
            lugarN += 1
            Total += j[LugarN][LugarM]
            continue

        if j[LugarN + 1][LugarM]  > j[LugarN][LugarM + 1] :
            LugarN += 1
            Total += j[LugarN][LugarM]
        elif j[LugarN + 1][LugarM] < j[LugarN][LugarM + 1] :
            LugarM += 1
            Total += j[LugarN][LugarM]
        else :
            LugarN += 1
            Total += j[LugarN][LugarM]
    print(Total)

mapa = [[0,1,2,3,4],
        [10,4,5,6,7],
        [40,1,2,5,8],
        [0,9,5,6,7],
        [0,3,6,7,19]]

jogo_ruim(mapa)



