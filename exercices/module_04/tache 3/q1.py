import random
liste = [random.randint(1, 20) for _ in range(100)]
sans_doublons = set(liste)
liste_triee = sorted(sans_doublons)
print(liste_triee)