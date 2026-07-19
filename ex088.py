from _operator import itemgetter
from time import sleep
from random import randint
dado = dict()
dado['jogador 1'] = randint(1, 6)
dado['jogador 2'] = randint(1, 6)
dado['jogador 3'] = randint(1, 6)
dado['jogador 4'] = randint(1, 6)
print('-='*15)
print('Valores sorteados no dado:')
print('-='*15)
for k, v in dado.items():
    sleep(1.5)
    print(f'{k} tirou o valor {v}')
sleep(1.5)
print('-='*15)
print('Ranking dos jogadores:')
print('-='*15)
ranking = sorted(dado.items(), key=itemgetter(1), reverse=True)
for i, v in enumerate(ranking):
    sleep(1.5)
    print(f'{i+1}º lugar: {v[0]} com valor {v[1]}')
