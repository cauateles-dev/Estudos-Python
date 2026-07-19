def area():
    print('-=' * 25)
    print('    Controle de Terrenos    ')
    print('-=' * 25)
    a = float(input('Largura (m):'))
    b = float(input('Comprimento (m):'))
    multiplicador = a * b
    print(f'A área de um terreno com dimensões {a}x{b} é igual a {multiplicador}m²')


area()