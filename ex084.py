spares=scol=maior=0
print('-='*10)
print('MATRIZ')
print('-='*10)
matriz=[[0,0,0],[0,0,0],[0,0,0]]
for linha in range(0,3):
    for coluna in range(0,3):
        matriz[linha] [coluna] = int(input(f'Digite um valor para a posição [{linha}],[{coluna}]: '))
print('-='*15)
for linha in range(0,3):
    for coluna in range(0,3):
        print(f'[{matriz[linha][coluna]:^5}]', end='')
        if matriz[linha][coluna]%2==0:
            spares+=matriz[linha][coluna]
    print()
print('-='*15)
print(f'A soma dos valores pares digitados é {spares}')
for linha in range(0,3):
    scol+=matriz[linha][2]
print(f'A soma dos valores da 3ª coluna é {scol}')
for coluna in range(0,3):
    if coluna ==0:
        maior=matriz[1][coluna]
    elif matriz[1][coluna]>maior:
        maior=matriz[1][coluna]
print(f'O maior valor da 2ª coluna é {maior}')
