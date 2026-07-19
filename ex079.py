num = []
num_par = []
num_impar = []
while True:
    valor = int(input('Digite um valor: '))
    num.append(valor)
    if valor % 2 == 0:
        num_par.append(valor)
    else:
        num_impar.append(valor)
    continuar = ' '
    while continuar not in 'SN':
        continuar = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
    if continuar in 'N':
        break
print(f'A lista completa {num}')
print(f'Os valores pares digitados foram: {num_par}')
print(f'Os valores impares digitados foram: {num_impar}')
