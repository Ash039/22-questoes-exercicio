n = [24, 39, 67, 666, 707]
print(f'Lista inicial: {n}')

n.append(900)
print(f'Após append(900): {n}')

n.insert(0, 5)
print(f'Após insert(0, 5): {n}')

r = n.pop()
print(f'Após pop(): {n}')

print(f'Valor retirado com pop(): {r}')
print(f'Tamanho final da lista: {len(n)}')