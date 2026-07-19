num = []
while True:
    valor = int(input('Digite um valor: '))
    if valor in num:
        print('Este valor já está na lista')
    else:
        num.append(valor)
        print('Valor adicionado com sucesso')
    continuar = ' '
    while continuar not in 'SN':
        continuar = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
    if continuar in 'N':
        break
print(f'Lista finalizada com {len(num)} valores')
for c, v in enumerate(num):
    print(f'na posiçaõ {c+1} encontra-se o valor {v}')
num.sort()
print(f'os valores digitados foram: {num}')
