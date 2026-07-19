sexo = str(input('Digite o seu sexo [M/F]: ')).upper().strip()[0]
while sexo not in 'MF':
    sexo = str(input('Dado informado inválido! Digite novamente[M/F]: ')).strip().upper()[0]
print('Sexo {} informado com sucesso!!'.format(sexo))