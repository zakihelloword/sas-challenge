
def factorielle (n) :
    resultat = 1
    for i in range(n):
        resultat *= (i + 1)
    return  resultat   

# print(factorielle (-5))
def est_carre_parfait (nombre) :
    for i in range(nombre+1):
        if i*i == nombre:
            return True
    return False
# print( est_carre_parfait (5))