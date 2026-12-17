frequencia = {}

for i in range(10):
    numero = int(input(f'Digite o {i + 1}º número inteiro: '))
    frequencia[numero] = frequencia.get(numero, 0) + 1

for numero in sorted(frequencia):
    print(f'{numero}: {frequencia[numero]}')