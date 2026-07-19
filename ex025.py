vel = float(input('\033[7;33mQual a velocidade do carro? \033[m'))
multa  = (vel - 80) * 7
if vel > 80:
     print('\033[7;31mVocê ultrapassou o limite de velocidade da pista\033[m')
     print('\033[7;31mVocê terá que pagar uma multa de {:.2f}R$\033[m'.format(multa))
else:
     print('\033[7;32mVocê não será multado,pois sua velocidade está no padrão da pista\033[m')

print('\033[4;36mVolte sempre\033[m!')
print('\033[7;30mDirija com cuidado!!\033[m')
