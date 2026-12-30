Hauteur=int(input("Hauteur :"))
for i in range(1+ Hauteur+1):
    espaces = " " * (Hauteur - i)
    etoiles = "*" * (2 * i - 1)
    print(espaces + etoiles)