def notas(*n, sit=False):
    r = dict()
    r['Total']= len(n)
    r['Menor']= min(n)
    r['Maior']= max(n)
    r['Média'] = sum(n)/len(n)
    if sit:
        if r ['Média'] >=7:
            r['Situação']='BOA'
        elif r ['Média'] >=5:
            r['Situação']='RAZOÁVEL'
        else:
            r['Situação']= 'RUIM'
    return r


#programa principal
resultado=(notas(5,7,10,sit=True))

for k,v in resultado.items():
    print(f'{k} = {v}')
