caderno = float(input('Digite o preço de um caderno: '))
quantidade = int(input('Digite a quantidade comprada: '))
valor_pago = float(input('Digite o valor entregue pelo cliente: '))

total = preco_caderno * quantidade
troco = valor_pago - total

print(f'Total da compra: R$ {total:.2f}')
print(f'Troco: R$ {troco:.2f}')