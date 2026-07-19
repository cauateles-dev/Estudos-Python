jogador = dict()
gols_partida = list()
jogador['nome'] = str(input('Nome do jogador: '))
partidas= int(input(f'Quantas partidas {jogador["nome"]} jogou? '))
for c in range(0, partidas):
    gols_partida.append(int(input(f'Quantos gols na partida {c+1}? ')))
jogador['gols'] = gols_partida[:]
jogador['total'] = sum(gols_partida)
print('-='*20)
print(f'O jogador {jogador["nome"]} jogou {partidas} partidas')
for i,v in enumerate(jogador['gols']):
    print(f'    =>Na partida {i+1}, fez {v} gols')
print(f'Foi um total de {jogador["total"]} gols')
