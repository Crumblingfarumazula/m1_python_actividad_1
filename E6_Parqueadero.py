# Parqueadero “RapidCar” — Tarifa escalonada
tarifa_por_hora = 2000
multa = 5000

horas = int(input("¿Cuántas horas estuvo el vehículo en el parqueadero? "))

if horas < 0:
    print("Error: no se permiten números negativos")
else:
    if horas <= 5:
        total = horas * tarifa_por_hora
    else:
        total = (horas * tarifa_por_hora) + multa
    print(f"El valor total a pagar es: ${total:,}")
    