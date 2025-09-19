#1
nombre = int(input("Donne un nombre: "))

if nombre > 0:
    print("Positif")

#2

if nombre < 0:
    print("Négatif")
    
#3

if nombre == 0:
    print("Nul")

#4

if (nombre%2) == 0:
    print("Pair")

#5

if (nombre%2) != 0:
    print("Impair")

#6
chaine = input("Donne un mot: ")

if "a" in chaine:
    print(True)

#7
print("Python" == "python")

#8
print(5 > 3)

#9
note = int(input("Donne une note: "))

print(note >= 10)

#10
if note >= 10:
    print("admis")
else:
    print("Ajourné")

#11
age = int(input("Donne ton age: "))
print(age > 18)

#12
mdp = input("Donne ton mot de passe: ")
print(mdp == "admin123")

#13
number = int(input("Donne un nombre: "))
if number > 1 and number < 100:
    print(True)

#14
caractère = input("donne une lettre: ")
if caractère in ("aeiouyAEIOUY"):
    print("True")

#15
if (nombre%3) == 0:
    print("Divisible par 3")

#16
if (nombre%7) == 0:
    print("Divisible par 7")

#17
nb1 = int(input("nombre1: "))
nb2 = int(input("nombre2: "))
print(nb1 == nb2)

#18
if nb1 != nb2:
    print(True)

#19
if nombre > 0 and (nombre%2) == 0:
    print(True)

#20
if len(chaine) == 0:
    print("vide")

#21
if note < 20 and note > 0:
    print(True)

#22
if nombre > 50 or nombre < 10:
    print(True)

#23
if age >= 18 :
    print("Il est majeur")
else:
    print("il est mineur")

#24
mdp = input("donne le mdp:")
mdp_sec = "123"
if mdp == mdp_sec and age >= 18:
    print("True")

#25
note1 = int(input("donne ta note: "))
if note1 >= 15:
    print("Excellent")
else:
    if note1 >= 10:
        print("Moyen")
    else:
        print("Insuffisant")