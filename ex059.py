p1 = int(input('Informe o 1º termo da PA: '))
r = int(input('Digite a razão da PA: '))
termo = p1
count = 1
total = 0
mais = 10
while mais != 0:
    total = total + mais
    while count <= total:
        print('{}'.format(termo))
        termo = termo + r
        count = count+1
    print('Pausa!!')
    mais = int(input('Quantos termos a mais você quer ver?'))
print('PA finalizada com {} termos'.format(total))
