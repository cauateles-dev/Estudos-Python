nota1 = float(input('Digite sua primeira nota: '))
nota2 = float(input('Digite sua segunda nota: '))
media = (nota1 + nota2) / 2
print('Contando que suas notas foram {:.2f} e {:.2f} a sua média foi {:.2f}'.format(nota1,nota2,media))
if media >= 7:
    print('O aluno está APROVADO!!')
elif media < 5:
    print('O aluno está REPROVADO!!')
elif 7>media>=5:
    print('O aluno está de RECUPERAÇÃO')
