from datetime import datetime
dados = dict()
dados['nome'] = str(input('Nome: '))
nascimento = int(input('Ano de nascimento: '))
dados['ctps'] = int(input('Carteira de trabalho [0 não tem]: '))
ano_atual = datetime.now().year
dados['idade'] = ano_atual - nascimento
if dados['ctps'] != 0:
    dados['ano de contratação'] = int(input('Ano de contratação: '))
    dados['salário'] = int(input('Informe o seu salário:R$ '))
    dados['Aposentadoria']= dados['idade']+((dados['ano de contratação']+35)-ano_atual)
print('-='*15)
for k, v in dados.items():
    print(f'  -{k} = {v}')
