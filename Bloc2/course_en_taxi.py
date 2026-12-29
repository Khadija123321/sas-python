prix=float(input("prix  au compteur :"))
heure=int(input("heure(0 à 23): "))
if prix <0 or heure < 0 or heure >23:
    print("erreur")
elif heure>=20 or heure<6:
    payer= prix*1.5
    print(f"a payer :{payer:2f}")
else:
    payer = prix
    print (f"a payer :{payer:2f}")





