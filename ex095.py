from time import sleep
def contador(i, f, p):
    if p == 0:
        p = 1
    if p < 0:
        p *= -1
    print('-' * 50)
    print(f'  Iniciando a contagem de {i} até {f} de {p} em {p} ')



    if i < f:
        cont = i
        while cont <= f:
            print(f'  {cont} ', end='')
            cont += p
            sleep(0.5)
        print('FIM')


    else:
        cont = i
        while cont >= f:
            print(f'  {cont} ', end='')
            cont -= p
            sleep(0.5)
        print('FIM')


contador(1, 10, 1)
contador(10, 0, 2)
print('-' * 50)
print('Agora é a sua vez de personalizar a contagem!')
ini = int(input('Inicio: '))
fim = int(input('Fim: '))
passo = int(input('Passo: '))
contador(ini, fim, passo)
print('-' * 50)
