
note = float(input( 'Note sur 20 : '))

if note <= 20 and note >= 0 :

    if note == 0 :
        print("nul")
    elif  note >= 16 :
        print('très bien')
    elif note >= 14 :
        print('Bien')   
    elif note >= 12 :
        print('Assez bien')      
    elif note >= 10 :
        print('Passable')    
    elif 0 < note < 10 :
        print('Non admis')

else :
    print('Note invalide')    