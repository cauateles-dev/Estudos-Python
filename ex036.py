from datetime import date
sexo = str(input('Digite o seu sexo (M/F): ')).upper()
if sexo == 'M':
    nascimento = int(input('Digite o ano do seu nascimento: '))
    ano_atual = date.today().year
    idade = ano_atual - nascimento
    print('Quem nasceu em {}, tem {} anos em {}'.format(nascimento, idade, ano_atual))
    if idade < 18:
        falta = 18 - idade
        ano_alistamento = ano_atual + falta
        print('Faltam {} anos para você se alistar '.format(falta))
        print('Você vai se alistar no ano de {}'.format(ano_alistamento))
    elif idade == 18:
        print('Procure uma Junta Militar para ficar em dia com as obrigações militares!!')
    elif idade > 18:
        passou = idade - 18
        ano_alistar = ano_atual - passou
        print('Você deveria ter se alistado há {} anos'.format(passou))
        print('Você deveria ter se alistado no ano de {}'.format(ano_alistar))
elif sexo == 'F':
    print('Como você é do sexo FEMIININO,não precisa se alistar! ')
else:
    print('OPÇÃO INVÁLIDA! TENTE NOVAMENTE!!')
