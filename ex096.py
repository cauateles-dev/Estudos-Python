from time import sleep
def maior(*num):
    sleep(1)
    print('-'*40)
    print('    ANALIZANDO OS NÚMEROS    ')
    print('-'*40)
    sleep(1)
    print(f'Ao todo, foram passados {len(num)} valores : {num}')
    sleep(1)
    print(f'O maior número desta sequência é o {max(num)}')


maior(10,23,5,6,87)
maior(0,89,6,4)
maior(4,7,1)