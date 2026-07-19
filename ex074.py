palavras = 'Python','Curso','Programação','Faculdade','Lugar','Piscina'
for p in palavras:
    print(f'\nNa palavra {p} temos as vogais: ',end=' ')
    for letras in p:
        if letras .lower() in 'a,á,â,ã,e,ê,é,i,í,o,ó,ô,õ,u,ú':
            print(letras,end=' ')
