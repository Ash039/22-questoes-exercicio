senha_correta = 'python123'
max_tentativas = 3
tentativas_usadas = 0
acesso_liberado = False

for a in range(max_tentativas):
    tentativa = input('Digite a senha: ')
    tentativas_usadas += 1

    if tentativa == senha_correta:
        acesso_liberado = True
        break

if acesso_liberado:
    print(f'Acesso permitido (tentativas usadas: {tentativas_usadas}).')
else:
    print(f'Acesso bloqueado (tentativas usadas: {tentativas_usadas}).')
