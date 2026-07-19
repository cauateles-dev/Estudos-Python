a = float(input('Valor do lado 1= '))
b = float(input('Valor do lado 2 = '))
c = float(input('Valor do lado 3= '))
if a+b>c and a+c>b and b+c>a:
    print( 'Esses segmentos formam um triângulo!')
    if a==b==c:
        print('As retas {} {} e {} formam um triângulo EQUILÁTERO! '.format(a,b,c))
    elif a!=b!=c!=a:
        print('As retas {} {} e {} formam um triângulo ESCALENO!'.format(a,b,c))
    else:
        print('As retas {} {} e {} formam um triângulo ISÓSCELES!'.format(a,b,c))
else:
    print(' Esses segmentos não formam um triângulo!')
