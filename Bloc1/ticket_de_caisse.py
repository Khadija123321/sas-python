article =input()
prix = float(input())
quantite =int(input ())
remise = float(input())
totale = prix*quantite 
remise = (totale*remise)/100
payer = totale - remise

print(f"{totale:.2f}")
print(f"{remise:.2f}")
print(f"{payer:.2f}")
