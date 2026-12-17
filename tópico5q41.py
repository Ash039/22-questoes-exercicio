n = int(input("Digite um número inteiro: "))

if n < 0:
    print("Erro: o fatorial não é definido para números negativos.")
else:
    fatorial = 1
    
    for i in range(1, n + 1):
        fatorial *= i

    print(f"Fatorial de {n} ({n}!) = {fatorial}")
