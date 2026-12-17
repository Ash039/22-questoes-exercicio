while True:
    entrada = input('Digite um número inteiro: ')
    try:
        numero = int(entrada)
        break  
    except ValueError:
        print("Entrada inválida: digite apenas um número inteiro.")

print(f'Número inteiro aceito: {numero}')
