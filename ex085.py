from random import sample
from time import sleep
print('-='*5,'Jogos da Mega Sena','-='*5)
quant = int(input('\nQuantos jogos você deseja fazer? '))
print('<>'*30)
print(f'Sorteando {quant} jogos....')
print('<>'*30)
jogos = []
for c in range(quant):
    palpite = sorted(sample(range(1,61),6))
    jogos.append(palpite)
    print(f'Jogo {c+1} : {palpite}')
    sleep(1)
print('<'*5,'Boa Sorte','>'*5)
