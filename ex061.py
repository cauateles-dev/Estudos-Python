soma = 0
valor = 0
numeros_digitados = 0
while valor != 999:
    valor = int(input('Digite um valor inteiro [999 para parar a contagem]: '))
    if valor != 999:
        soma += valor
        numeros_digitados += 1
print('Você digitou {} números diferentes de 999 e a soma entre eles é de {}'.format(numeros_digitados, soma))