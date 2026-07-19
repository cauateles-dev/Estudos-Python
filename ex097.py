from random import randint
from time import sleep
def sorteio(lista):
    print('Sorteando os 5 valores da lista!')
    for c in range(1,6):
        n = randint(1,20)
        lista.append(n)
        print(f'{n} ', end='')
        sleep(0.5)
    print('FIM')


def somapar(lista):
    soma = 0
    for valor in lista:
        if valor % 2 == 0:
            soma += valor

    print(f'Somando os valores pares da lista!')
    sleep(0.5)
    print(f'{lista} -> {soma}')
    sleep(0.5)


números = list()
sorteio (números)
somapar (números)
