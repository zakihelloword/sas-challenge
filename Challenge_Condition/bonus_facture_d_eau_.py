
volume = int(input('Volume en m³ : '))

if volume >= 0 :

    if volume == 0 :
        print('nombre null')

    elif 0 < volume <= 6 :
        print(f'À payer : {volume * 2:.2f} DH')

    elif 6 < volume <= 14 :
        print(f'À payer : {volume * 5:.2f} DH')

    else :
        print(f"À payer : {82 + (volume - 20) * 8:.2f} DH ")

else :
    print('erreur : tu ne peux pas entrer un nombre négatif')        