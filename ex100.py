def ficha(nome='<desconhecido>', gols=0):
    print(f'O jogador {nome} fez {gols} gol(s) no campeonato.')

    print('-=-=-=-=-=FICHA DO JOGADOR-=-=-=-=-=')
    print(f'NOME : {nome}')
    print(f'GOLS : {gols}')
    print('-='*18)


def inicio(nome='<desconhecido>', gols=0):
    if gols.isnumeric():
        gols = int(gols)
    else:
        gols = 0
    if nome.strip() == '':
        ficha(gols=gols)
    else:
        ficha(nome, gols)

nome = input('Nome do jogador: ')
gols = input(f'Quantos gols o jogador {nome}  fez na partida ? ')

inicio(nome, gols)
