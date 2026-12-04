nom_equipement = "SW01"
debit = 987.654321
nb_paguets = 123456789
taux_perte = 0.03456

print("Equipement : %s" %nom_equipement)
print("Debit : %s.2f Mbits" %debit)
print ("Nombre de Paquets : %d" %nb_paquets)
print ("\nEquipement: {}".format(nom_equipement))
print ("Débit: {:.2f} Mbits".format(debit))
print ("Nombre de Paquets: {}". format (nb_paquets))

print (f" \nEquipement : {nom_equipement}")
print(f"Débit : {debit:.2f} Mbits")
print (f"Taux de perte : {taux_perte: .2%}")
print (f"Nombre de Paquets : {nb_paquets}" )
print (f"Nombre de Paquets : {nb_paquets:,}")
print (f"Nombre de Paquets : fnb_paquets: _}")
print (f"Nombre de Paquets : *{nb_paquets:>12}*")
print(f"Nombre de Paquets : *{nb_paquets: ^12}*")
print (f"Nombre de Paquets : *{nb_paquets: <12}*")