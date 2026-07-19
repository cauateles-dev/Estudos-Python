tabela= ('Flamnego','Palmeiras','Cruzeiro','Mirassol','Botafogo',
         'Bahiia','São Paulo','Fluminense','Bragantino','Corintians',
         'Ceará','Grêmio','Internacional','Santos','Atlético MG',
         'Vasco','Vitória','Juventude','Fortaleza','Sport')
for pos,t in enumerate(tabela):
    print(f'{pos+1}º{t}')
print('-='*30)
print(f'Os 5 primeiros colocados são: ')
for pos in range(0,5):
    print(f'{pos+1}º {tabela[pos]}')
print('-='*30)
print('Os 4 últimos colocados são: ')
for pos in range(16,20):
    print(f'{pos+1}º {tabela[pos]}')
print('-='*30)
print('A ordem alfabética dos clubes é: ')
for c in sorted(tabela):
    print(f'{tabela.index(c)+1}º {c}')
print('-='*30)
print('O time do Mirassol está em {}º lugar'.format(tabela.index('Mirassol')+1))
print('-='*30)
