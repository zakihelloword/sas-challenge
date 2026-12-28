
Durée_en_secondes = int(input('Durée en secondes : '))

heure = Durée_en_secondes // 3600
reste1 = Durée_en_secondes % 3600
minutes = reste1 // 60
reste2 = reste1 % 60
secondes = reste2

print(f'{"%02d" %(heure)} h {"%02d" % (minutes)} min {"%02d" %(secondes)} s')


