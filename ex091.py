dados = dict()
copia_dados = list()
soma_idades = 0
while True:
    dados.clear()
    dados['nome'] = str(input('Digite o seu nome: '))
    while True:
        dados['sexo'] = str(input('Digite o seu sexo (M/F): ')).upper()[0]
        if dados['sexo'] in 'MF':
            break
        print('ERRO!! DIGITE APENAS MASCULINO[M] OU FEMININO[F]')
    dados['idade'] = int(input('Digite sua idade: '))
    soma_idades += dados['idade']
    copia_dados.append(dados.copy())
    while True:
        continuar = str(input('Deseja continuar? [S/N]: ')).upper()[0]
        if continuar in 'SN':
            break
        print('ERRO!! Digite apenas SIM[S] OU NÃO[N]')
    if continuar == 'N':
        break
print('-=' * 30)
print(f'Ao todo foram cadastradas {len(copia_dados)} pessoas')
media = soma_idades / len(copia_dados)
print(f'A média de idade do grupo foi de {media:.2f} anos')
mulheres = [p['nome'] for p in copia_dados if p['sexo'] == 'F']
if not mulheres:
    print('Não houveram mulheres cadastradas')
else:
    print('As mulheres cadastradas foram:', ', '.join(mulheres))
print('-=' * 30)
print('Pessoas com idade acima da média:')
for p in copia_dados:
    if p['idade'] >= media:
        print(f"Nome = {p['nome']} | Sexo = {p['sexo']} | Idade = {p['idade']}")
print('-=' * 30)
print('<< ENCERRANDO >>')
