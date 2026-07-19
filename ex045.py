soma = 0
cont = 0
for numero in range(1,501,2):
    if numero % 3 == 0:
        soma = soma + numero
        cont = cont+1
print('A soma entre todos os {1} números ímpares de 1 até 500 e múltiplos de 3 é : {0}'.format(soma,cont))
