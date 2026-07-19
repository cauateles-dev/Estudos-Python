valores = list()
for c in range(1,6):
    valores.append(int(input(f'Digite o {c}º valor: ')))
for c , v in enumerate(valores):
    print(f'Na posição {c+1} encontra-se o valor {v}')
print(f'O maior valor digitado foi {max(valores)} e está na posição  ')
for c, v in enumerate(valores):
    if v == max(valores):
        print(f'[{c}] ', end='')
print(f'O menor valor digitado foi {min(valores)} e está na posição  ')
for c, v in enumerate(valores):
    if v == min(valores):
        print(f'[{c}] ', end='')
