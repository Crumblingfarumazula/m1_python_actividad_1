# Restaurante "El Sabor Colombiano" — Menú + bebida opcional + IVA
menu = 12000
bebida = 3000
iva = 0.19

opcion = input("¿Deseas agregar bebida por $3.000? (si/no): ").lower()
if opcion == "si":
    total = menu + bebida
elif opcion == "no":
    total = menu
else:
    print("Opción no válida. Se tomará como 'no'.")
    total = menu

total_con_iva = total + (total * iva)

print(f"El valor total a pagar (con IVA) es: ${total_con_iva:.0f}")