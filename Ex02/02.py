#Um mapa de jogo é representado por uma matriz J de dimensão N ×M onde cada célula possui uma pontuação. O jogador começa em J[0][0] e só pode se mover para a direita ou para baixo. Escreva uma função que calcule a maior pontuação possível que o jogador pode coletar ao chegar em J[N −1][M −1].

def jogo_ruim(j):
    N = len(j)
    m = len(j[0])
    