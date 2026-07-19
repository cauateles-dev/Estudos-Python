from datetime import date
ano = int(input('Digite seu ano de nascimento: '))
ano_atual = date.today().year
idade = ano_atual - ano
print('Quem nasceu em {} tem {} anos em {}'.format(ano,idade,ano_atual))
if idade  <= 9:
    print('Você pertence à categotia MIRIM, já que possui {} anos.'.format(idade))
elif idade <= 14:
    print('Você pertence à categoria INFANTIL, já que possui {} anos'.format(idade))
elif idade <= 19:
    print('Você pertence à categoria JUNIOR, já que posui {} anos'.format(idade))
elif idade <= 25:
    print('Você pertence à categoria SÊNIOR, já que possui {} anos'.format(idade))
else:
    print('Você pertence à categoria MASTER, já que possui {} anos'.format(idade))