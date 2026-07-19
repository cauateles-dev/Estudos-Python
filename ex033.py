#informação do comprador
casa = float(input('Informe o valor da casa: R$'))
salario_pessoa = float(input('Informe o seu salário: R$'))
anos = int(input('Em quantos anos você  prtetende pagar a casa? '))
#prestação
valor = casa / (anos*12)
minimo = salario_pessoa * 30 / 100
print('Para pagar uma casa de {:.2f}R$ em {} anos'.format(casa, anos))
print('Você terá que pagar o valor de {:.2f}R$'.format(valor))
#condições
if valor <= minimo:
    print('Limite aprovado!!')
else:
    print('Limite reprovado!!')
