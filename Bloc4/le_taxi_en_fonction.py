"""exercice taxi Bloc2"""

"""prix=float(input("prix  au compteur :"))
heure=int(input("heure(0 à 23): "))
if prix <0 or heure < 0 or heure >23:
    print("erreur")
elif heure>=20 or heure<6:
    payer= prix*1.5
    print(f"a payer :{payer:2f}")
else:
    payer = prix
    print (f"a payer :{payer:2f}")"""


def prix_course(compteur, heure):
  if heure < 6 or heure >= 20:
        return compteur * 1.5
  else: 
        return compteur
assert prix_course(10, 19)==10
assert prix_course(10, 20)==15,0
assert prix_course(10,5 )==15,0
