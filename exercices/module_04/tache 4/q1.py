notes = [12, 15, 9, 18, 15, 12]

moyenne = sum(notes) / len(notes)
print("Moyenne :", moyenne)

plus_frequente = notes[0]
max_compte = 0
for valeur in notes:
    compte = notes.count(valeur)
    if compte > max_compte:
        max_compte = compte
        plus_frequente = valeur

print("Valeur la plus fréquente :", plus_frequente)