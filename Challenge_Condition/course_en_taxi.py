le_prix_au_compteur = int(input('enter le prix au compteur : '))
heure = float(input("enter l'heure  de 0 à 23 : "))


if heure < 24 and heure > 0 and le_prix_au_compteur > 0 :

    print('Prix au compteur : ',le_prix_au_compteur)
    print(f'Heure (0 à 23) :{heure:.2f} h')

    if heure >= 20 or heure < 6 :
        print(f'À payer : {le_prix_au_compteur * 1.5:.2f} DH' )
    else :
        print(f'À payer : {le_prix_au_compteur:.2f} DH') 

else :
    print("ERREUR : le prix doit être  un nombre strictement positif ET l'heure doit être  entre 0 et 23")       