tabuada = int(input('Digite um número inteiro para descobrir a sua tabuada: '))
print('\nAbaixo está a tabuada completa do número {} de 0 até 10:\n'.format(tabuada))
for c in range(0,11):
    print('{} x {:2} = {}'.format(tabuada,c,tabuada*c))
