pessoas = []
dados_pessoas = []
while True:
    dados_pessoas.append(str(input('Nome: ')))
    dados_pessoas.append(float(input('Peso:KG')))
    pessoas.append(dados_pessoas[:])
    dados_pessoas.clear()
    continuar = ' '
    while continuar not in 'SN':
        continuar =str(input('Deseja continuar? [S/N] ')).upper()[0]
    if continuar == 'N':
        break
print('-='*30)
print(f'Ao todo, você cadastrou {len(pessoas)} pessoas')
pesos = [p[1] for p in pessoas]
maior = max(pesos)
menor = min(pesos)
print(f'\nO maior peso digitado foi {maior}KG e corresponde a ')
for p in pessoas:
    if p[1] == maior:
        print(f'[{p[0]}]',end='')
print()
print(f'\nO menor peso digitado foi {menor}KG e corresponde a ')
for p in pessoas:
    if p[1] == menor:
        print(f'[{p[0]}]',end='')
print()
