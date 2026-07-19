from random import randint
temtativas = 0
pc = randint(0,10)
print('Vou pensar em um número, tente adivinhar!!')
tentativas = 1
acertou = False
while not acertou:
    jogador = int(input('Digite um número entre 0 e 10: '))
    tentativas += 1
    if jogador == pc:
        acertou = True
        print('Você acertou, parabéns!!')
    else:
        if jogador < pc:
            print('Mais... Tente novamente!')
        elif jogador > pc:
            print('Menos... Tente novamente!')
print('Foram necessárias {} tentativas'.format(tentativas))
