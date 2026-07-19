soma = 0
cont = 0
for num in range(1,7):
    numero = int(input('Digite o {}º valor: '.format(num)))
    if numero % 2 == 0:
        soma = soma + numero
        cont = cont+1
print('A soma dos {} números pares digitados é igual a {}'.format(cont,soma))