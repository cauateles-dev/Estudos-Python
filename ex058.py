p1 = int(input('Informe o 1º termo da PA: '))
r = int(input('Digite a razão da PA: '))
termo = p1
count = 1
while count <= 10:
    print('{}'.format(termo,end = ' '))
    termo = termo + r
    count = count+1