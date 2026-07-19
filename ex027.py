viaja = float(input('Informe a distância da sua viajem em km:'))
print('Já que você frá uma viajem de {:.2f}km'.format(viaja))
if viaja <=200:
    preço = viaja*0.50
else:
    preço = viaja*0.45
print('Pagará um valor de {:.2f}R$'.format(preço))
