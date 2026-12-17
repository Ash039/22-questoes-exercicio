n = float(input('Digite um número de 0 a 10: '))

while n < 0 or n > 10:
	print('Nota inválida')
	n = float(input('Digite um número de 0 a 10: '))
	
print(f'Primeira nota válida: {n}')