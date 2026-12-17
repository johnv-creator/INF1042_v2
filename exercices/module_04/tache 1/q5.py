phrase = input("Entrez une phrase : ")

voyelles = "aeiouy"
nombre_voyelles = 0

for caractere in phrase:
    if caractere.lower() in voyelles:
        nombre_voyelles += 1

print("Nombre total de voyelles :", nombre_voyelles)