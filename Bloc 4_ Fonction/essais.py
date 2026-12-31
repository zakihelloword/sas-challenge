# Question 1 :
def double_affiche(x):
    print(x * 2)

def double(x):
    return x * 2

a = double_affiche(4)
b = double(4)
print("a =", a)
print("b =", b, "et b + 1 =", b + 1)# a affiche none car on a pas utlisé return

# Question 2 :
def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
# assert double(-1) == 2 # affiché erreur car l'égalité est fausse
print("tout va bien")

# Question 3 :
def mention(note) :
    return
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
    