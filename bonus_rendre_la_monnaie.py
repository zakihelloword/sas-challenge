
Monnaie_à_rendre = int(input('Monnaie à rendre : '))

Billets_de_50 = Monnaie_à_rendre // 50
reste1 = Monnaie_à_rendre % 50

Billets_de_20 = reste1 // 20
reste2 = reste1 % 20

Pièces_de_10 = reste2 // 10
reste3 = reste2 % 10

Pièces_de_5 = reste3 // 5
reste4 = reste3 % 5

Pièces_de_2 = reste4 // 2
reste5 = reste4 % 2

Pièces_de_1 = reste5 // 1

print(f"Billets de 50 : {Billets_de_50}")
print(f"Billets de 20 : {Billets_de_20}")
print(f"Pièces de 10 : {Pièces_de_10}")
print(f"Pièces de 5 : {Pièces_de_5}")
print(f"Pièces de 2 : {Pièces_de_2}")
print(f"Pièces de 1 : {Pièces_de_1}")

#mkdir Challenge_python
#cd Challenge_python
#git init
#code README.md          # écris une ligne de présentation, enregistre
#git status
#git add README.md
#git commit -m "Ajoute le README"
#git log --oneline