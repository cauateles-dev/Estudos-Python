texto = str(input('Digite uma palavra ou frase qualquer: ')).upper()
texto_limpo = texto.replace(' ','').lower()
inverso = texto_limpo[::-1]
if texto_limpo == inverso:
    print('Você digitou um palíndromo!!')
else:
    print('Isso não é um palíndromo!!')