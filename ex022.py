f = str(input('Crie uma frase qualquer: ')).upper().strip()
print('A letra A aparece {} vezes na frase'.format(f.count('A')))
print('A primeira letra A aparece na posição {}'.format(f.find('A')+1))
print('A última vez que aparece a letra A é na posição {}'.format(f.rfind('A')+1))
