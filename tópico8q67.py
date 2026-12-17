python_oficina = {'Ash', 'Camilly', 'Isadora', 'Isabelle', 'Rafaela'}
robotica_oficina = {'Kelly', 'Rafael Levi', 'Isadora', 'Camilly', 'Ash'}

nas_duas = sorted(python_oficina & robotica_oficina)         
em_pelo_menos_uma = sorted(python_oficina | robotica_oficina) 
apenas_python = sorted(python_oficina - robotica_oficina)   
total_diferentes = len(em_pelo_menos_uma)

print('Presentes nas duas oficinas:', nas_duas)
print('Presentes em pelo menos uma:', em_pelo_menos_uma)
print('Apenas em Python:', apenas_python)
print('Total de pessoas diferentes:', total_diferentes)
