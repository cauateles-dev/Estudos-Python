def ajuda(com):
    help(com)


def título(msg):
    tam=len(msg)+4
    print('-=' * tam)
    print(f'  {msg}')
    print('-=' * tam)


comando=''
while True:
    título = 'SISTEMA DE AJUDA PYHELP'
    comando=str(input('Função ou biblioteca[DIGITE FIM PARA SAIR]-> '))
    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)
print('FIM DO PROGRAMA, ATÉ LOGO!!')
