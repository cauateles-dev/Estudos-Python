from math import cos,sin,tan,radians
ang = float(input('Digite o valor do ângulo para descobrir suas medidas: '))
s = sin(radians(ang))
print ('Seno de {:.2f} é igual a = {:.2f}'.format(ang,s))
c = cos(radians(ang))
print ('Cosseno de {:.2f} é igual a = {:.2f}'.format(ang,c))
t = tan(radians(ang))
print ('Tangente de {:.2f} é igual a = {:.2f}'.format(ang,t))

