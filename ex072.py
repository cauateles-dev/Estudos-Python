while True:
    num = (int(input('Digite o primeiro valor: ')),
           int(input('Digite o segundo valor: ')),
           int(input('Digite o penúltimo valor: ')),
           int(input('Digite o último valor: ')))
    print(f'Você digitou os números: {num}')
    print(f'O número 9 apareceu {num.count(9)} vezes')
    if 3 in num:
        print(f'O número 3 apareceu na {num.index(3)+1}ª posição ')
    else:
        print('O número 3 foi digitado nenhuma vez')
    pares = [n for n in num if n %2==0]
    if pares:
        print(f'Os pares digitados foram: {pares}')
    else:
        print('Nenhum número par foi digitado')
    continuar = ' '
    while continuar not in 'SN':
        continuar = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
    if continuar == 'N':
        break
print('Programa finalizado com sucesso')
