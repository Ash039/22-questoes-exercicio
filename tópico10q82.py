nomes = ['Ash', 'Isadora', 'Camilly']
caminho_arquivo = 'nomes.txt'

with open(caminho_arquivo, 'w', encoding='utf-8') as arquivo:
    for nome in nomes:
        arquivo.write(f'{nome}\n')

with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
    conteudo = arquivo.read()

print('Conteúdo lido do arquivo:')
print(conteudo)
