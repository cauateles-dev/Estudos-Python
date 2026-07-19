from random import randint
v = 0
while True:
    jogador = int(input('Digite um valor: '))
    pc = randint(1, 10)
    total = jogador + pc
    tipo = ' '
    while tipo not in 'PI':
        tipo = str(input('Você escolhe Par ou Ímpar? [P/I] ')).strip().upper()[0]
    print(f'Você escolheu {jogador} e o pc {pc}, a soma é igual a {total}')

    if total % 2 == 0:
        resultado = 'P'
    else:
        resultado = 'I'

    if tipo == resultado:
        print('Você ganhou!')
        v += 1
        print('Vamos jogar novamente...')
    else:
        print('Você perdeu!')
        break

print(f'GAME OVER!! Você venceu {v} vezes')
