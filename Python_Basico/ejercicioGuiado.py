print("---- Clasificador Nivel Gamer ----")
name = input("Ingresa tu nombre: ")
hours = int(input("¿Cuantas horas llevas jugando? "))
is_competitive = input("¿Juegas competitivo? (Y/N)")

if hours < 10:
	category = "Novato"
	message = "Bienvenido al mundo gamer"
elif hours < 50:
	category = "Casual"
	message = "Ya le estás agarrando el ritmo"
elif hours < 200:
	category = "Gamer"
	message = "Definitivamente sabes lo que haces"
elif hours >= 200 and is_competitive == 'Y':
	category = "PRO"
	message = "Eres una leyenda viviente"
else:
	category = "Gamer"
	message = "Tienes la experiencia pero aún no entras al competitivo"

#mostrar el resultado
print(f"{name}, tu categoria es {category}")
print(message)
