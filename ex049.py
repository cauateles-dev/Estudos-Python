num = int(input('Digite um número e veja se ele é primo ou não: '))
div = 0
for c in range(1,num+1):
    if num %c ==0:
        print('\033[32m',end=' ')
        div += 1
    else:
        print('\033[31m',end=' ')
    print('{}'.format(c),end=' ')
print('\n\033[m O número {} foi divisível {} vezes.'.format(num,div))
if div == 2:
    print('Ele é primo')
else:
    print('Ele não é primo')
