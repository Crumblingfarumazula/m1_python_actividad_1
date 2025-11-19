# Heladería “Frosty” — Sabor y topping
precios = {
    "chocolate": 1500,
    "vainilla":3500
}
topping = 1000
total = 0

sabor = input("¿Qué sabor de helado deseas (chocolate/vainilla)? ").lower()
if sabor not in precios:
    print("Sabor no disponible.")
else:
    respuesta = input("¿Deseas agregar topping por $1000 (si/no)?").lower()
    if respuesta == "si":
        total = print(f"el valor de su helado de {sabor} mas topping de {topping}  es de {precios[sabor]} + {topping}")
    else:
        print(f"el valor de su helado de {sabor} es de {precios[sabor]}")   

    total = precios[sabor]
    if respuesta == "si":
        total = total + topping


print(f"El total a pagar es: ${total:.0f}")
