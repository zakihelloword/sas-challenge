#question 1 :
total = 0
for n in range(1, 4):
    total = total + n
    print("tour", n, "total", total)

#question 2 :
a = 1
while a <= 3:
    a = a + 1
    print("n à la sortie :", a)    

#question 3
for n in range(1, 10):
    if n == 4:
        continue
    if n == 8:
        break
    print(n)  

#question 4:
while True :
    mot = input("entrer zaki : ")
    if mot =='stop' :
        print('sortir de la boucle')
        break