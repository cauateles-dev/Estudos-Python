a = int(input('Digite o primeiro número:'))
b = int(input('Digite o segundo número: '))
c = int(input('Digite o terceiro número: '))
#menor valor
menor = a
if b<a and b<c:
    menor = b
if c<a and c<b:
    menor = c
#maior valor
maior =a
if b>a and b>c:
    maior = b
if c>a and c>b:
    maior = c
print('O maior número digitado foi o {}'.format(maior))
print('O menor número digitado foi o {}'.format(menor))
