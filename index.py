
import random

randnumber = random.randint(1, 100)
usernumb = 0
tries = 0

while tries < 7:
    try:
        usernumb = int(input("Was ist deine Zahl? "))
    except ValueError:
        print("Bitte gib eine gültige Zahl ein!")
        continue

    if usernumb < 1 or usernumb > 100:
        print("Bitte gib eine Zahl von 1-100 ein!")
        continue

    tries += 1

    if randnumber > usernumb:
        print("Zu klein")

    elif randnumber < usernumb:
        print("Zu gross")

    else:
        print(f"Perfekt! Du hast die richtige Zahl getippt! Du hast {tries} Versuche gebraucht!")
        break

    if usernumb != randnumber and tries == 7:
        print(f"Du hast zu viele Versuche gebraucht! Die Zahl war {randnumber}.")
        anotherone = (input("willst du nochmal spielen? (j/n)"))
        if anotherone == "j":
            tries = 0
        else:
            break

    
