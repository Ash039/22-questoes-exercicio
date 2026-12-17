agua = float(input('Consumo de água da casa em metros cúbicos: '))

if agua < 0:
    print('Valor inválido.')

else:

    if agua <= 10:
        f1 = agua * 2
        f2 = 0
        f3 = 0
    elif agua > 10 and agua <= 20:
        f1 = 10 * 2
        f2 = (agua - 10) * 3
        f3 = 0
    elif agua >= 20:
        f1 = 10 * 2
        f2 = 10 * 3
        f3 = (agua - 20) * 5

total = f1 + f2 + f3

print(f'Faixa 1: {f1}')
print(f'Faixa 2: {f2}')
print(f'Faixa 3: {f3}')
print(f'Total a ser pago: {total}')