def leialnt(msn):
    num=False
    valor =0
    while True:
        n = str(input(msn))
        if n.isnumeric():
            valor = int(n)
            num=True
        else:
            print('ERRO!! DIGITE UM NÚMERO VÁLIDO!')
        if num:
            break
    return valor



n = leialnt('Digite um número inteiro: ')
print(f'Você digitou o número {n}')