print('='*30)
print('{:^30}'.format('BANCO DEV'))
print('='*30)
valor = int(input('Digite um valor para sacar: '))
total = valor
cedula_atual = 50
tot_cedula = 0
while True:
    if cedula_atual >= total:
        total-=cedula_atual
        tot_cedula+=1
    else:
        if tot_cedula > 0:
            print('Total de {} cédulas de {}R$'.format(tot_cedula, cedula_atual))
        if cedula_atual == 50:
            cedula_atual = 20
        elif cedula_atual == 20:
            cedula_atual = 10
        elif cedula_atual == 10:
            cedula_atual = 1
        total_cedula = 0
        if total == 0:
            break
print('='*30)
