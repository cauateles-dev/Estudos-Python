#número digitado pelo usuário
num = int(input('Digite um número inteiro e veja as opções: '))
#opções
print('1 = BINÁRIO\n2 = OCTAL\n3 = HEXADECIMAL')
#escolhendo uma das opções
escolha = int(input('Qual opção você escolhe? '))
#condições
if escolha == 1:
    print('O número {} convertido para BINÁRIO é {:2}'.format(num, bin(num)[2:]))
elif escolha == 2:
    print('O número {} convertido para OCTAL é {:2}'.format(num, oct(num)[2:]))
elif escolha == 3:
    print('O número {} convertido para HEXADECIMAL é {:2}'.format(num, hex(num)[2:]))
else:
    print('Opção INVÁLIDA! Tente novamente!!')
