p1 = int(input('Digite o primeiro termo de uma PA: '))
r = int(input('Digite a razão desta PA: '))
print('Os 10 primeiros termos desta PA são:')
for pa in range(10):
    termos = p1 + (pa*r)
    print(termos,end=' -> ')
print('FIM')
