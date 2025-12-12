text = input("Entrez un mot ou une phrase : ")

length = len(text)
upper = text.upper()
lower = text.lower()
reverse = text[::-1]

print(f"Longueur : {length}")
print(f"Majuscules : {upper}")
print(f"Minuscules : {lower}")
print(f"Inversé : {reverse}")

# Bonus : test de palindrome
clean = text.replace(" ", "").lower()
if clean == clean[::-1]:
    print("C'est un palindrome.")
else:
    print("Ce n'est pas un palindrome.")
