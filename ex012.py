s = float(input('Digite o valor do seu salário:R$ '))
r = s+(s*15/100)
print ('O salário do funcionário, que era de R${:.2f} devido ao reajuste de 15% passará a ser de R$ {:.2f}'.format(s,r))
