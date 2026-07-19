from random import randint
from time import sleep
itens = ('Pedra🪨','Papel📄','Tesoura✂️')
computador = randint(0,2)
print('Suas opções: ')
print('[0] - PEDRA🪨\n[1] - PAPEL📄\n[2] - TESOURA✂️')
pessoa = int(input('Escolha a sua jogada: '))
print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PO!!!')
sleep(1)
print('-='*20)
print('O computador escolheu {}'.format(itens[computador]))
print('A sua jogada foi {}'.format(itens[pessoa]))
print('-='*20)
if computador == 0:#pc joga pedra
    if pessoa == 0:
        print('EMPATE!!🤝')
    elif pessoa == 1:
        print('VOCÊ VENCEU!!🏆')
    elif pessoa == 2:
        print('O COMPUTADOR GANHOU!!🤖')
    else:
        print('JOGADA INVÁLIDA, TENTE NOVAMENTE!!❌')
elif computador == 1:#pc joga papel
    if pessoa == 0:
        print('O COMPUTADOR GANHOU!!🤖')
    elif pessoa == 1:
        print('EMPATE!!🤝')
    elif pessoa == 2:
        print('VOCÊ VENCEU!!🏆')
    else:
        print('JOGADA INVÁLIDA, TENTE NOVAMENTE!!❌')
elif computador == 2:#pc joga tesoura
    if pessoa == 0:
        print('VOCÊ VENCEU!!🏆')
    elif pessoa == 1:
        print('O COMPUTADOR GANHOU!!🤖')
    elif pessoa == 2:
        print('EMPATE!!🤝')
    else:
        print('JOGADA INVÁLIDA, TENTE NOVAMENTE!!❌')
