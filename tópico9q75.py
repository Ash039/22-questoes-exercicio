def celsius_para_fahrenheit(c):
    return c * 9 / 5 + 32


def fahrenheit_para_celsius(f):
    return (f - 32) * 5 / 9


def menu_conversao():
    print('1 - Celsius para Fahrenheit')
    print('2 - Fahrenheit para Celsius')
    opcao = input('Escolha uma opção (1 ou 2): ')

    if opcao == '1':
        c = float(input('Digite a temperatura em °C: '))
        f = celsius_para_fahrenheit(c)
        print(f'{c} °C = {f:.2f} °F')
    elif opcao == '2':
        f = float(input('Digite a temperatura em °F: '))
        c = fahrenheit_para_celsius(f)
        print(f'{f} °F = {c:.2f} °C')
    else:
        print('Opção inválida.')

original_c = 37.0
ida_f = celsius_para_fahrenheit(original_c)
volta_c = fahrenheit_para_celsius(ida_f)
diferenca = abs(volta_c - original_c)

print(f'Original: {original_c} °C -> Ida: {ida_f} °F -> Volta: {volta_c} °C')
print(f'Diferença absoluta: {diferenca}')
print('Teste correto:', diferenca <= 0.000001)

menu_conversao()
