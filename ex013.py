dia = int(input('Por quantos dias o carro foi alugado?'))
km = float(input('O carro andou quamtos quilômetros?'))
kmd = (dia*60)+(km*0.15)
print('Você terá que pagar o valor de R${:.2f} por ter utilizado o carro durante {} dias e andado nele po {:.2f}km'.format(kmd,dia,km))

