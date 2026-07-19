maoir = 0
menor = 0
soma = 0
quantidade = 0
lista = []
resp = 'S'
while resp in 'S':
    num = int(input('Digite um número inteiro: '))
    soma += num
    quantidade += 1
    lista.append(num)
    if quantidade == 1:
        maior = num
        menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num
    resp = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
media = soma / quantidade
print('Você digitou {} números'.format(quantidade))
print('O maior número digitado foi {}'.format(maior))
print('O menor número digitado foi {}'.format(menor))
print('A média dos números digitados foi de: {:.2f}'.format(media))
print('Os números digitados foram: {}'.format(lista))
