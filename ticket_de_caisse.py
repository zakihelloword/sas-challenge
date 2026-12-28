
Article = input('Article : ')
Prix  = float(input('Prix  : '))
Quantité  = int(input('Quantité  : '))
Remise   = int(input('Remise en % : '))


Total = Quantité * Prix
Remise = Total * Remise / 100
payer = Total - Remise


print(f"{Quantité} x {Article}")

print(f'Total : {Total:.2f} DH ')
print(f'Remise : {Remise:.2f} DH')
print(f'À payer : {payer:.2f} DH ')