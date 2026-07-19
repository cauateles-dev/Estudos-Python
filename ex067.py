total = 0
valormaior_milreais = 0
menorvalor = 0
contador = 0
barato = ''
while True:
    nome = str(input('Nome do produto -> '))
    valor = float(input('Valor do produto -> '))
    contador += 1
    total+=valor
    if valor > 1000:
        valormaior_milreais+=1
    if contador == 1 or valor == menorvalor:
        menorvalor = valor
        barato = nome
    resp = ' '
    while resp not in 'SN':
        resp = str(input('Deseja continuar ? [S/N] -> ')).strip().upper()[0]
    if resp == 'N':
        break
print(f'Ao todo, tivemos {valormaior_milreais} produtos com valores maiores que 1000.00R$')
print(f'O total da compra foi de {total}R$')
print('O produto mais barato foi {} e custou {}'.format(barato,menorvalor))
