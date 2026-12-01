
heures = int(input("Entrez le nombre d'heures travaillées : "))
salaire_horaire = float(input("Entrez le salaire horaire : "))

salaire = 0
if heures <= 160:
    salaire = heures * salaire_horaire
elif heures <= 200:
    salaire = 160 * salaire_horaire
    salaire += (heures - 160) * (salaire_horaire * 1.25)
else:
    salaire = 160 * salaire_horaire
    salaire += 40 * (salaire_horaire * 1.25)
    salaire += (heures - 200) * (salaire_horaire * 1.5)

print(f"\nLe salaire de l'ouvrier est : {salaire:.2f} €")
