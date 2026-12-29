pnombre = int(input("Premier nombre : "))
dnombre = int(input("Deuxième nombre : "))

if pnombre == 0 or dnombre == 0:
    print("Produit nul")
elif (pnombre > 0 and dnombre > 0) or (pnombre < 0 and dnombre < 0):
    print("Produit positif")
else:
    print("Produit négatif")