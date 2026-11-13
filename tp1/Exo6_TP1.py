minutes = int(input("Entrez le nombre de minutes écoulées depuis le début du mois : "))

jours = minutes // (24 * 60)
reste = minutes % (24 * 60)

heures = reste // 60
minutes_restantes = reste % 60

print("Jour du mois :", jours + 1)
print("Heure :", heures, "h", minutes_restantes, "min")