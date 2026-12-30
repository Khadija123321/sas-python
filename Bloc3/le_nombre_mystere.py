secret = 37
essais=0
n =0
while n !=secret:
     n = int(input("Ton nombre : "))
     essais=essais+1
     if  n>secret :
        print("trop grand")
     elif  n<secret :
        print("trop petit")
     else :
        print("bravo")
