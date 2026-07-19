from time import sleep
from random import randint
pc = randint(0,20)
print('-=-'*20)
print('\033[7;37m Vou pensar em um número, tente descobrir... \033[m')
print('-=-'*20)
print('\033[7;32m AGUARDE UM INSTANTE.... \033[m')
sleep(4)
eu = int(input('\033[7;33m Digite um número entre 0 e 20: \033[m'))
if eu == pc:
    print('\033[34m PARABÉNS!!Você pensou no mesmo número que eu \033[m')
else:
    print('\033[31m QUE AZAR!! Você pensou no número {1} e eu no número {0} \033[m'.format(pc, eu))
