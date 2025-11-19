"""Cine "la estrella" - Tarifas por edad

Reglas:
- Menores de 5 años: entrada gratis
- 5 a 11 años: $5,000
- 12 a 59 años: $8,000
- 60 años o más: $4,000 (descuento adulto mayor)
- Edad negativa: mostrar error
"""

edad = ""


edad = int(input("Ingrese su edad: "))

if edad <5:
 print("entrada gratis")
elif edad >=60:
 print("Valor de la entrada es: $4,000")
elif edad >=12:
    print("Valor de la entrada es: $8,000")
elif edad >=5:
  print("Valor de la entrada es: $5,000")
else:
    print("edad invalida")