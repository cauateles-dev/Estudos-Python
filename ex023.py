nome = str(input('Digite seu nome completo: ')).strip()
print('Prazer em te comnhecer, {}'.format(nome))
print('Seu primeiro mome é: {}'.format(nome.split()[0]))
print('Seu último nome é: {}'.format(nome.split()[-1]))