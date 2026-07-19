def voto(ano):
    from datetime import date
    atual = date.today().year
    idade = atual - ano
    if idade < 16:
        return f'Com {idade} anos: VOTO Negado'
    elif idade < 18 or idade >= 65:
        return f'Com {idade} anos: VOTO Opcional'
    else:
        return f'Com {idade} anos: VOTO Obrigatório'


nasc = int(input('Em que ano você nasceu? '))
print(voto(nasc))





