n1 = int(input('\033[7;37mDigite um número: \033[m'))
n2 = int(input('\033[7;37mDigite um outro número: \033[m'))
s = n1+n2
sub = n1 - n2
m = n1*n2
d = n1 / n2
di = n1 // n2
e = n1 ** n2
print('\033[7;37mA soma vale : \033[31m{}\033[7;37m ,a subtração vale : \033[32m{}\033[m'. format(s,sub))
print ('\033[7;37mA  divisão inteira vale : \033[34m{}\033[7;37m, a potenciação vale: \033[35m{}\033[m'.format(di,e))
print ('\033[7;37mA multiplicação vale : \033[33m{}\033[7;37m, e a divisão vale:\033[36m{:.2f}\033[m'. format(m,d))



