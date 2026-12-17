pecas = int(input('Digite a quantidade de peças: '))
capacidade = int(input('Digite a capacidade de uma caixa: '))

caixas_completas = pecas // capacidade
pecas_restantes = pecas % capacidade

caixas_necessarias = caixas_completas + (1 if pecas_restantes > 0 else 0)

print(f'{caixas_completas} caixas completas, {pecas_restantes} peças restantes e {caixas_necessarias} caixas necessárias.')
