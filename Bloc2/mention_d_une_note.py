Note=int(input("Note sur 20 :"))
if Note < 0 or Note > 20:
    print("Note invalide")
elif Note >16 :
    print(" tres Bien")
elif Note >14 :
    print(" bien")
elif Note >12 :
    print("assez bien")
elif Note >10 :
    print("Passable")
else:
    print("Non admis")


