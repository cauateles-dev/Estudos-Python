from time import sleep

print('='*30)
print('\033[1;32;40mAnalisando um triângulo\033[m')
print('='*30)
a = float(input('Valor do lado 1= '))
b = float(input('Valor do lado 2 = '))
c = float(input('Valor do lado 3= '))
print('='*30)
print('\033[1;34;40mPROCESSANDO...\033[m')
print('='*30)
sleep(3)
if a+b>c and a+c>b and b+c>a:
    print('\033[7;32m Esse triângulo existe \033[m')
else:
    print('\033[7;31m Esse triângulo não existe \033[m')


