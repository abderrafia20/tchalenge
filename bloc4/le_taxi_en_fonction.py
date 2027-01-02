class MyExcep(Exception):
    pass

def prix_course(compteur, h):
    
        if h >= 20 or h<=6 :
            payer = compteur * 0.2 + compteur
        else :
            payer = compteur
        return payer
    
        



try:
    compteur = int(input("donner Prix au compteur :"))
    h = float(input("donner Heure (0 à 23) :"))
    if h<0 or h>23 :
        raise MyExcep("heure entre 0 a 23 !!")
    if compteur < 0 or h is None :
        raise MyExcep("invalide prix and h")
    print("À payer :", prix_course(compteur, h), "DH")
except MyExcep as a :
    print("erreur :", a)
