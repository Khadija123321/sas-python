import math
x1 = float(input("donnes la valeur x1:"))
y1 = float (input("donnes la valeur y1:")) 
x2 = float (input("donnes la valeur x2:"))
y2 = float (input("donnes la valeur y2:"))

distance =math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(f"distance:{distance:.2f}")