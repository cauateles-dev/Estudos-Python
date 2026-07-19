numerospi = [[],[]]
for c in range(1,8):
    num = int(input(f'Digite o {c}º valor: '))
    if num%2==0:
        numerospi[0].append(num)
    else:
        numerospi[1].append(num)
print('-='*30)
print(f'Os números pares digitados foram: {sorted(numerospi[0])} ', end='')
print(f'\nOs números ímpares digitados foram: {sorted(numerospi[1])} ', end='')
