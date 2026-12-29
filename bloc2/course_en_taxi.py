# prixC = int(input("donner Prix au compteur :"))
# h = float(input("donner Heure (0 à 23) :"))
# while (h<0 or h>23):
#     h = float(input("donner Heure entre 0 à 23 !! :"))

class MyExcep(Exception):
    pass

try:
    prixC = int(input("donner Prix au compteur :"))
    h = float(input("donner Heure (0 à 23) :"))
    if h<0 or h>23 :
        raise MyExcep("heure entre 0 a 23 !!")
    if prixC < 0 or h is None :
        raise MyExcep("invalide prix and h")
    if h >= 20 or h<=6 :
        payer = prixC * 0.2 + prixC
    else :
        payer = prixC
    print("À payer :", payer, "DH")
except MyExcep as a :
    print("erreur :", a)



