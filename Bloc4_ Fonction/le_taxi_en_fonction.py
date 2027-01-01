
def prix_course(compteur, heure) :
    
    if heure < 24 and heure > 0 and compteur > 0 :

        if heure >= 20 or heure < 6 :
               return compteur * 1.5  
        else :
               return compteur
    else :
        return "ERREUR"

assert prix_course(10, 19) == 10
assert prix_course(10, 20) == 15.0
assert prix_course(10, 5) == 15.0
print("tout va bien")

    

