# Librería “El Saber” — Descuento estudiante + cupón
precio_libro = 25000
descuento_estudiante = 0.15
descuento_cupon = 0.10

es_estudiante = input("¿Eres estudiante? (si/no): ").lower()
if es_estudiante == "si":
    total = precio_libro * (1 - descuento_estudiante)

    cupon = input("¿Tienes un cupón? Ingresa el código (o presiona Enter si no tienes): ").upper()
    if cupon == "ELDENRING":
        total = total * (1 - descuento_cupon)
        print("Cupón aplicado correctamente.")
    else:
                if cupon != "":
                    print("Cupón no válido")

    print(f"Precio con descuento de estudiante: ${precio_libro * (1 - descuento_estudiante):,.0f}")
    print(f"Total a pagar: ${total:,.0f}")
else:
    print("No aplica descuento. El cupón no es válido para no estudiantes.")
    print(f"Total a pagar: ${precio_libro:,.0f}")