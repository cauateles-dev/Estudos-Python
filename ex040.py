peso = float(input('Informe o seu peso: KG'))
altura = float(input('Informe sua altura: M'))
imc = peso / (altura * altura)
print('Contando que seu peso é {}kg e sua altura é de {}m'.format(peso, altura))
print('O seu imc é de {:.1f} Portanto'.format(imc))
if imc < 18.5:
    print('Você está abaixo do peso')
elif 18.5<= imc < 25:
    print('Seu peso é o ideal')
elif 25<=imc < 30:
    print('Você está sobrepeso')
elif 30<=imc < 40:
    print('Você está obeso')
else:
    print('Você está na obesidade mórbida, procure um médico urgente!!')
