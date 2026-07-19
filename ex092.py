jogador = dict()
gols_partida = list()
desempenho = list()
from time import sleep
while True:
    sleep(1.5)
    jogador.clear()
    gols_partida.clear()
    jogador['nome'] = str(input('Nome do jogador: '))
    partidas= int(input(f'Quantas partidas {jogador["nome"]} jogou? '))
    for c in range(0, partidas):
        gols_partida.append(int(input(f'Quantos gols na partida {c+1}? ')))
    jogador['gols'] = gols_partida[:]
    jogador['total'] = sum(gols_partida)
    desempenho.append(jogador.copy())
    while True:
        resp = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
        if resp in 'SN':
            break
        print('ERRO!! DIGITE APENAS SIM(S) OU NÃO(N)')
    if resp == 'N':
        break
print('-=' * 30)
print('Cod',end=' ')
for k in jogador.keys():
    print(f'{k:<15}', end='')
print()
for k,v in enumerate(desempenho):
    print(f'{k:<3} ', end='')
    for d in v.values():
        print(f'{str(d):<15}', end='')
    print()
print('-=' * 30)
while True:
    buscar = int(input('Deseja ver o desempenho de qual jogador?[999 para parar o programa] '))
    if buscar == 999:
        break
    if buscar >= len(desempenho):
        print(f'ERRO!! NÃO EXISTE JOGADOR COM O CÓDIGO DE BUSCA {buscar}')
    else:
        print(f'- Levantamento do jogador {desempenho[buscar]["nome"]}:')
        for i,g in enumerate(desempenho[buscar]['gols']):
            print(f'  No jogo {i+1} fez {g} gols')
    print('-=' * 30)
print('<< ENCERRANDO>>')
