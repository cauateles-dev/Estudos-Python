s=quant=0
while True:
    n = int(input('Digite um número inteiro [999 para parar a contagem]: '))
    if n == 999:
        break
    s+=n
    quant+=1
print(f'Você digitou {quant} valores e a soma deles é igual a {s}')
