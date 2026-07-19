n = input('Digite seu nome: ')
print ('{},diga-me sua quantia em reais para que eu possa mostrar a você sua quantidade de dólares,e euros'.format(n) )
d1 = float(input('Informe seu valor em reais: R$'))
print ('Contando que a cotação atual do dólar é de 5.60 e do euro é de 6.26, você tem o equivalente a USD${:.2f} e EUR${:.2f}'.format(d1/5.60,d1/6.26))

