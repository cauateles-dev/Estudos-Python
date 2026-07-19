from math import hypot
cat1 = float(input('Digite o valor do cateto oposto: '))
cat2 = float(input('Digite o valor do cateto adjacente: '))
hip = hypot(cat1,cat2)
print ('A hipotenusa entre os valores {:.2f} e {:.2f} é igual a {:.2f}'.format(cat1,cat2,hip))

