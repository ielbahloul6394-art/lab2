
try:
    a = float(input("Entrez le premier nombre : "))
    b = float(input("Entrez le second nombre : "))
except ValueError:
    print("Erreur : vous devez entrer des nombres valides.")
    exit()

op = input("Choisissez une opération (+, -, *, /) : ")

if op == '+':
    r = a + b
elif op == '-':
    r = a - b
elif op == '*':
    r = a * b
elif op == '/':
    if b == 0:
        print("Erreur : division par zéro.")
        exit()
    r = a / b
else:
    print("Erreur : opérateur invalide.")
    exit()

print(f"{a} {op} {b} = {r}")
