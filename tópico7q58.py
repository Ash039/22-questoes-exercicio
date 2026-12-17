numeros = []
for i in range(10):
    valor = int(input(f'Digite o {i + 1}º número inteiro: '))
    numeros.append(valor)

pares = []
for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)

print('Lista original:', numeros)
print('Lista de pares:', pares)
