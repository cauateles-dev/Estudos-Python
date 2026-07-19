num = []
for c in range(1,6):
    valor = int(input(f'Digite o {c}º valor: '))
    if len(num) == 0 or valor >= num[-1]:
        num.append(valor)
        print('Adicionado ao final da lista...')
    else:
        pos = 0
        while pos < len(num):
            if valor <= num[pos]:
                num.insert(pos,valor)
                print(f'Adicionado na posição {pos+1} da lista')
                break
            pos += 1
print(f'Os valores em lista são {num}')
