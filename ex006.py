f = input('\033[7;37mPor favor, digite seu nome: \033[m')
print('\033[7;37m{}, informe-nos suas notas abaixo por favor \033[m'.format(f))
t1 = float(input('\033[7;37mDigite sua primeira nota: \033[m'))
t2 = float(input('\033[7;37mDigite sua segunda nota: \033[m'))
t3 = (t1+t2)/2
print ('\033[7;37mA sua média do bimestre foi: \033[31m{}\033[m'.format(t3))


