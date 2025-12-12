choix = input("Voulez-vous convertir aussi une valeur Fahrenheit ? (o/n) : ")

if choix.lower() == "o":
    try:
        f2 = float(input("Entrez la température en Fahrenheit : "))
    except ValueError:
        print("Erreur : valeur non valide.")
        exit()

    c2 = (f2 - 32) * 5/9
    k2 = c2 + 273.15

    print(f"{f2}°F = {c2}°C = {k2} K")
