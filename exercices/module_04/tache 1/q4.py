phrase = input("Entrez une phrase : ")

mots = phrase.split()

print("Nombre total de mots :", len(mots))
print("Mots réunis par des tirets :", "-".join(mots))