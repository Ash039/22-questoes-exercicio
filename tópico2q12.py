total_segundos = int(input('Digite o total de segundos: ')

horas = total_segundos // 3600
resto_horas = total_segundos % 3600

minutos = resto_horas // 60
segundos = resto_horas % 60

print(f'{horas} hora(s), {minutos} minuto(s) e {segundos} segundo(s).')
