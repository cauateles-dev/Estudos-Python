nome = str(input('Digite o seu nome completo:')).strip()
sim_ou_nao = ''
if format('SILVA' in nome.upper()) == 'True':
    sim_ou_nao = '"Sim"'
else:
    sim_ou_nao = '"Nao"'
print('O seu nome possui Silva {}'.format(sim_ou_nao))