
Premier_nombre = int(input('premier nombre : '))
Deuxième_nombre = int(input('Deuxième nombre : '))

if Premier_nombre == 0 or Deuxième_nombre == 0 :
    print('Produit nul')

elif Premier_nombre > 0 and Deuxième_nombre < 0 or Premier_nombre < 0 and Deuxième_nombre > 0  :
    print('produit négatif')

elif Premier_nombre > 0 and Deuxième_nombre > 0 or Premier_nombre < 0 and Deuxième_nombre < 0  :
    print('produit positif')    