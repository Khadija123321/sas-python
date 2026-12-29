volume = float(input("Volume en m³ : "))

if volume < 0:
    print("Erreur : volume négatif")
elif volume <= 6:
    payer = volume*2
    print(f"À payer : {payer:.2f} DH")
elif volume <=20:
    payer = 12 + (volume - 6)*5
    print(f"À payer : {payer:.2f} DH")
else:
    payer = 82 + (volume - 20) *8
    print(f"À payer : {payer:.2f} DH")