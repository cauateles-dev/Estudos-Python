dados = dict()
dados['nome'] = str(input('Digite o nome do aluno: '))
dados['media'] = float(input(f'Digite a média de {dados["nome"]}: '))
if dados['media'] >= 6:
    dados['situação'] = 'Aprovado'
elif 5<= dados['media'] <6:
    dados['situação'] = 'Recuperação'
else:
    dados['situação'] = 'Reprovado'
print('-='*15)
for k, v in dados.items():
    print(f'    - {k} = {v}')
#keys = chave / volues = valores