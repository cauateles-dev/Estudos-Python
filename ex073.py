listagem = 'Arroz',30,'Acúcar',5,'Frango',15,'Refrigerante',12,'Batata',7.85,'Acem',40.54
print('='*20)
print('Lista de preços')
print('='*20)
for pos in range(0,len(listagem)):
    if pos % 2 == 0:
        print(f'{listagem[pos]:.<40}', end='')
    else:
        print(f'R${listagem[pos]:.<7.2f}')
