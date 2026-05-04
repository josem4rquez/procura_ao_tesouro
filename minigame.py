import numpy as np

mapa =  np.random.randint(1, 10, size=(7, 7))

while True:
    tesouro_linha, tesouro_coluna = np.random.randint(0, 7, size=2)
    if (tesouro_linha, tesouro_coluna) != (0, 0):
        break

posicao_jogador = (0, 0)
pontuacao = 0

def mostrar_mapa (mapa, posicao_jogador):
    mapa_com_jogador = mapa.copy()
    linha, coluna = posicao_jogador
    mapa_com_jogador[linha, coluna] = -1
    mapa_com_jogador_string = np.char.mod('%2d', mapa_com_jogador)
    mapa_com_jogador_string[mapa_com_jogador == '-1'] = 'P'

    print("\n Mapa Atual: ")
    for linha in mapa_com_jogador_string:
        print(' '.join(linha))

while True:
    mostrar_mapa(mapa, posicao_jogador)

    direcao = input('Informe a direção que você planeja seguir (cima, baixo, esquerda, direita): ').strip().lower()

    movimentacao = {
        'cima': (-1, 0),
        'baixo': (1, 0),
        'esquerda': (0, -1),
        'direita': (0, 1),
        'c': (-1, 0),
        'b': (1, 0),
        'e': (0, -1),
        'd': (0, 1),
    }

    if direcao in movimentacao:
        novo_posicao = (posicao_jogador[0] + movimentacao[direcao][0],
                        posicao_jogador[1] + movimentacao[direcao][1])
    else:
        print('Posição Inválida! Digite outra')
        continue

    if not (0 <= novo_posicao[0] < mapa.shape[0] and
            0 <= novo_posicao[1] < mapa.shape[1]):
        print("Movimentação Fora dos Limites do Mapa! Digite outra")
        continue

    posicao_jogador = novo_posicao
    pontuacao += 1

    if posicao_jogador == (tesouro_linha, tesouro_coluna):
        mostrar_mapa(mapa, posicao_jogador)
        print("\n ======= Parabéns! O Tesouro foi encontrado! ======== "
              f"\n Pontuação Final: {pontuacao}"
              f"\n O Tesouro foi encontrado na posição: {int(tesouro_linha), int(tesouro_coluna)}")
        break