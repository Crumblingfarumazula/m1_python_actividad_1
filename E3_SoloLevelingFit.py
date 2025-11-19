# Gimnasio "Solo Leveling Fit" — Motivación + Bono
dias = int(input("¿Cuántos días entrenaste esta semana? "))
if dias >= 4:
    print("¡Felicidades! Has ganado un bono de motivación.")
elif dias >= 2:
    print("Buen trabajo, pero puedes esforzarte más para ganar un bono.")
else:
    print("Necesitas entrenar más para mejorar tu salud y ganar un bono.")

puntos_energia = int(input("¿Cuántos puntos de energía tienes? "))
if puntos_energia > 0:
    print("¡Genial! Puedes usar tus puntos de energía para mejorar tu entrenamiento.")