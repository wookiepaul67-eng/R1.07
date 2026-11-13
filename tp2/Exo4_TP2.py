BASE = 4
fromage = 800
eau = 2
ail = 2
pain = 400
nbConvives = int(input("La recette est faite pour combien de personnes ?  "))
nouveau_fromage = fromage * nbConvives / BASE
nouveau_eau = eau * nbConvives / BASE
nouveau_ail = ail * nbConvives / BASE
nouveau_pain = pain * nbConvives / BASE
print("Pour faire une fondue fribourgeoise pour {nbConvives} personnes, il vous faut :")
print(f"- {nouveau_fromage} gr de fromage")
print(f"- {nouveau_eau} dl d'eau")
print(f"- {nouveau_ail} gousse(s) d'ail")
print(f"- {nouveau_pain} gr de pain")


