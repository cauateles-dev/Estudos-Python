soma_idades = 0
media_idade = 0
nomemaisvelho = 0
totmulher20 = 0
for p in range (1,5):
    print('--- {}ª PESSOA ---'.format(p))
    nome = str(input('NOME: ')).strip()
    idade = int(input('IDADE: '))
    sexo = str(input('SEXO [M/F]: ')).strip()
    soma_idades += idade
    '''if p == 1 and sexo in 'Mm':
        nomemaisvelho = nome
        maioridadedohomem = idade'''
    if sexo in 'Mm' and idade >= maioridadedohomem:
        maioridadedohomem = idade
        nomemaisvelho = nome
    if sexo in 'Ff'and idade<20:
        totmulher20 +=1
media_idade = soma_idades / 4
print('A média de idade do grupo é de {} anos'.format(media_idade))
print('O homem mais velho tem {} anos e se chama {}'.format(maioridadedohomem, nomemaisvelho))
print('Ao todo são {} mulheres com menos de 20 anos'.format(totmulher20))
