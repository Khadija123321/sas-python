"""def factorielle(n):
 resultat=1
 for i in range (1, n+1):
  
      resultat= resultat * i
      print(resultat)
 return resultat
print(factorielle(5))"""

"""assert factorielle(5) == 120
assert factorielle(0) == 1"""

def est_carre_parfait(nombre):
    i = 0
    while i * i < nombre:
        i = i + 1
    return i * i == nombre

print(est_carre_parfait(49))

"""assert est_carre_parfait (49)==True
assert est_carre_parfait (50)==False"""

   
