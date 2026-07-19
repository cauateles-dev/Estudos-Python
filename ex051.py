from datetime import date
ano_atual = date.today().year
maior = 0
menor = 0
lista1 = []
lista2 = []
for c in range(1,8):
    nasc = int(input('Em que ano a {}º pessoa nasceu? '.format(c)))
    idade = ano_atual - nasc
    if idade >=21:
        maior +=  1
        lista1.append(nasc)
    else:
        menor +=1
        lista2.append(nasc)
print('No total, tivemos {} pessoas maiores de idade, pois nasceram nos anos->{}'.format(maior,lista1))
print('E também tivemos {} pessoas menores de idade, pois nasceram nos anos->{}'.format(menor,lista2))
