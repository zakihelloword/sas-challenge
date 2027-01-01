
N=0
i = 0
while N != 37 :
    N = int(input('Ton nombre : '))
    if N > 37 :
        print('Trop grand')

    elif N < 37 :
        print('Trop petit')
    i +=  1
    
print('Bravo, trouvé en', i ,'essais')