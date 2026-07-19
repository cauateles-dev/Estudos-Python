lista = []
while True:
    num = int(input('Digite um valor: '))
    lista.append(num)
    continuar = ' '
    while continuar not in 'SN':
        continuar = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
    if continuar in 'N':
            break
lista.sort(reverse=True)
print(f'A lista ordenada de forma decrescente é {lista}')
print(f'A lista possui {len(lista)} valores')
if 5 in lista:
    print(f'O número 5 se encontra na lista')
else:
    print('O número 5 não foi digitado na lista')
