"""Panaderia de Don Pancho - Descuentos por cantidades."""
precio_pan = 300

cantidad = int(input("Ingrese la cantidad de panes que desea comprar: "))

if cantidad < 0:
    print("cantidad invalida")
else:
    
    total = cantidad * precio_pan
        
    if cantidad > 50:
        total *= 0.8 # 20% de descuento
    elif cantidad > 20:
        total *= 0.9 # 10% de descuento
    print(f"El total a pagar es: ${total:.0f}")