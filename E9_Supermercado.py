# Supermercado “AhorroMax” — Descuentos y envío

precio_producto = 2000
envio = 5000

cantidad = int(input("¿Cuántas unidades compraste? "))

total = cantidad * precio_producto

if cantidad >= 30:
    descuento = total * 0.15  # 15% descuento
elif cantidad >= 10:
    descuento = total * 0.05  # 5% descuento
else:
    descuento = 0


total_con_descuento = total - descuento

if total_con_descuento < 50000:
    total_con_descuento += envio
    print("Se agregó un costo de envío de $5.000.")


print(f"\nSubtotal: ${total}")
print(f"Descuento aplicado: ${descuento:.0f}")
print(f"Total a pagar: ${total_con_descuento:.0f}")