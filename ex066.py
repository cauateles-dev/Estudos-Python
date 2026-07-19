maioridade = 0
homem_cadastrado = 0
totmulher20 = 0
while True:
    print('-'*20)
    print('Cadatre uma pessoa')
    print('-'*20)
    idade = int(input('Idade: '))
    sexo = ' '
    while sexo not in 'MF':
        sexo = str(input('Sexo: [M/F]: ')).upper()[0]
    if idade >= 18:
        maioridade = maioridade + 1
    if sexo == 'F' and idade <20:
        totmulher20 = totmulher20 + 1
    if sexo == 'M':
        homem_cadastrado = homem_cadastrado + 1
        print('-' * 20)
    continuar = ' '
    while continuar not in 'SN':
        continuar = str(input('Continuar? [S/N]: ')).upper()[0]
    if continuar == 'N':
            break
print('-'*20)
print('Ao fim dos cadastros, tivemos os seguintes dados:')
print('-'*20)
print('Pessoas com mais de 18 anos -> {}'.format(maioridade))
print('Mulheres com menos de 20 anos -> {}'.format(totmulher20))
print('A quantidade de homens cadstrados é de {}'.format(homem_cadastrado))
