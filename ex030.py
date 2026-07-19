fun = float(input('Informe o valor do seu salário: '))

if fun>1250:
    aumento = fun+(fun*10/100)
else:
    aumento = fun+(fun*15/100)
print('Com o aumento, seu salário será de {:.2f}'.format(aumento))