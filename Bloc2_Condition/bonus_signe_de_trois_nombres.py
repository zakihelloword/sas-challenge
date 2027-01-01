
num1 = int(input('premier nombre : '))
num2 = int(input('Deuxième nombre : '))
num3 = int(input('troisième nombre : '))

if num1 == 0 or num2 == 0 or num3 == 0 :
    print('Produit null')

elif num1 > 0 and num2 > 0 and num3 > 0 :
    print('produit positif ')
elif num1 > 0 and num2 < 0 and num3 < 0 :
    print('produit positif ')
elif num1 < 0 and num2 < 0 and num3 > 0 :
    print('produit positif ')
elif num1 < 0 and num2 > 0 and num3 < 0 :
    print('produit positif ')    

elif num1 < 0 and num2 < 0 and num3 < 0 :
    print('produit négatif')
elif num1 < 0 and num2 > 0 and num3 > 0 :
    print('produit négatif')
elif num1 > 0 and num2 < 0 and num3 > 0 :
    print('produit négatif')
elif num1 > 0 and num2 > 0 and num3 < 0 :
    print('produit négatif')        