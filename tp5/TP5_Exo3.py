texte = input("Entrez un mot ou une phrase : ")


texte_epure = ""
for c in texte.lower():
    if c.isalpha():
        texte_epure += c

if texte_epure == texte_epure[::-1]:
    print("C'est un palindrome !")
else:
    print("Ce n'est pas un palindrome.")
