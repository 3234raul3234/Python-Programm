import random

randnumber = random.randint(1, 100)
usernumb = 0
tries = 0

while tries < 7:
    try:
        usernumb = int(input("Gib eine Zahl von 1-100 ein: "))
    except ValueError:
        print("Gib eine gültige Zahl ein!")
        continue

    if usernumb < 1 or usernumb > 100:
        print("Gib eine Zahl von 1-100 ein!")
        continue

    tries += 1

    if randnumber > usernumb:
        print("Zu klein")

    elif randnumber < usernumb:
        print("Zu gross")

    else:
        print(f"Du hast Richtig geraten, du hast {tries} Versuche gebraucht.")
        break

if usernumb != randnumber and tries == 7:
    print(f"Du hast über 7 versuche Gebraucht, die Zahl war {randnumber}.")
