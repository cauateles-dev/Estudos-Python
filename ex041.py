valor = float(input('Informe o valor da compra:R$ '))
print('Opões de pagamento: ')
print('1 - À VISTA CHEQUE / DINHEIRO\n 2 - CARTÃO À VISTA\n 3 - CARTÃO EM ATÉ 2X\n 4 - 3X OU MAIS NO CARTÃO ')
opcao = int(input('Selecione a opção de pagamento: '))
if opcao == 1:
    total = valor - (valor * 10 / 100)
elif opcao == 2:
    total = valor - (valor * 5 / 100)
    print('A sua compra de {:.2f}R$ vai custar R$ {:.2f} SEM JUROS'.format(valor, total))
elif opcao == 3:
   total = valor
   parcela = total / 2
   print('A sua compra será parcelada em até 2x de R$ {:.2f}'.format(parcela))
elif opcao ==4:
   total = valor + (valor * 20 / 100)
   quant = int(input('Quantas parcelas? '))
   parcela = total / quant
   print('Sua compra será parcelada em {}x de R$ R${:.2f} COM JUROS'.format(quant, parcela))
print('sua compra de {:.2f}R$ custará R$ {:.2f} no final'.format(valor, total))
