texto = input('Digite o nome completo: ')

partes = texto.split()

if len(partes) == 0:
    print('Nome vazio')
else:
    nome_organizado = ' '.join(partes)
    print(f'Nome organizado: {nome_organizado}')
    print(f'Quantidade de partes: {len(partes)}')
