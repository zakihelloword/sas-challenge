# question 1 et 2
nombre = int(input('entrer le nombre : '))
if nombre % 2 == 0 :
    print ('le nombre est pair')
else :
    print('le nombre est impair')    

# question 3 
note = 16
if note >= 10 :
    print('admis')
elif note >= 14 :
    print('très bien')   # 16 donne admis

# question 4
La_note = int(input("entrer la note : "))
if La_note == 0 :
    print('null')
elif 0 < La_note <= 20 :
    print('note')
elif La_note < 0 or La_note > 20 :
    print('pas de  note')