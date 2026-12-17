texto = input('Digite um texto: ')

texto_minusculo = texto.lower()
vogais = ['a', 'e', 'i', 'o', 'u']

contagem = {vogal: texto_minusculo.count(vogal) for vogal in vogais}
total_vogais = sum(contagem.values())

for vogal in vogais:
    print(f'{vogal}: {contagem[vogal]}')
    
print(f'Total de vogais: {total_vogais}')
