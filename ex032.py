sal = float(input('Digite o valor do seu salário:R$'))
if sal > 1250:
    novo = sal + (sal * 10 / 100)
    print('O seu novo salário é de {:.2f}'.format(novo))
else:
    novo = sal + (sal * 15 / 100)
    print('O seu novo salário é de {:.2f}'.format(novo))
