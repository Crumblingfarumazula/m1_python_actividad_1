# Empresa “TecnoPlus” — Evaluación compuesta

tecnica = float(input("Ingresa la nota de la prueba técnica (0.0 - 5.0): "))
logica = float(input("Ingresa la nota de la prueba lógica (0.0 - 5.0): "))

if 0 <= tecnica <= 5 and 0 <= logica <= 5:
    nota_final = (tecnica * 0.7) + (logica * 0.3)

    print(f"\nTu nota final es: {nota_final:.2f}")

    if nota_final >= 3:
        print("Resultado:  Aprobado")
    elif nota_final >= 2:
        print("Resultado:  Revisión")
    else:
        print("Resultado:  Reprobado")
else:     print("Las notas deben estar entre 0.0 y 5.0")