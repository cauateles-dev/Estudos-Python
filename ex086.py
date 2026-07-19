dados_pessoas = []
while True:
    nome = (str(input('Digite seu nome: ')))
    nt1=(float(input('Digite sua 1º nota: ')))
    nt2=(float(input('Digite sua 2º nota: ')))
    media = (nt1+nt2)/2
    dados_pessoas.append([nome, [nt1, nt2], media])
    continuar = ' '
    while continuar not in 'SN':
        continuar = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
    if continuar == 'N':
        break
print('-='*40)
print(f'{"Nº":<4} {"NOME":<10} {"MÉDIA":<8}')
print('_'*26)
for i,a in enumerate(dados_pessoas):
    print(f'{i:<4}{a[0]:<10}{a[2]:<8.2f}')
print('_'*26)
print('=-'*40)
while True:
    opc = int(input('Deseja ver as notas de qual aluno?[999 para parar o programa] '))
    if opc == 999:
        print('Finalizando...')
        print('=-'*40)
        break
    if opc <= len(dados_pessoas)-1:
        print(f'As notas de {dados_pessoas[opc][0]} são:{dados_pessoas[opc][1]}')
print('Volte Sempre!!!')
