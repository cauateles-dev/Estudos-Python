while True:
    n = int(input('Digite um número e veja a sua tabuada: '))
    if n <0:
        break
    print('='*20)
    for c in range(1,11):
        print(f'{n}x{c}={n*c}')
    print('='*20)
print('Programa de tabuada encerrado!!')