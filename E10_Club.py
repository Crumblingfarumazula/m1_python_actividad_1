# Club “Noche Estelar” — Acceso + validación documento
edad = int(input("Por favor, ingresa tu edad:"))
documento = input("¿Tienes documento de identidad? (si/no): ").lower()

if edad < 18:
    print(" Entrada denegada.")
else:
    if documento == "si":
        print(" Bienvenido al Club Noche Estelar.")
    else:
        print(" Debe presentar documento.")