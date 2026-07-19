print('-='*30)
print('Sequência de FIBONACCI')
print('-='*30)
n = int(input('Quantos termos da sequência,deseja vizualizar? '))
t1 = 0
t2 = 1
print('{} -> {}'.format(t1, t2), end='')
count = 3
while count <= n:
    t3 = t1 + t2
    print('{} -> '.format(t3), end='')
    t1 = t2
    t2 = t3
    count += 1
print('FIM')
