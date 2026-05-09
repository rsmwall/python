km = float(input('km: '))
days = int(input('days: '))

value_km = km * .15
value_days = days * 60

print(f'R$ {value_km + value_days}')