import random

randnumber = random.randint(1, 100)
usernumb = 0
tries = 0
results = []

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
        print(
            f"Perfekt! Du hast die richtige Zahl getippt! Du hast {tries} Versuche gebraucht!"
        )

    if usernumb == randnumber or tries == 7:
        if usernumb != randnumber:
            print(f"Du hast zu viele Versuche gebraucht! Die Zahl war {randnumber}.")
            results.append(0)
        else:
            results.append(tries)
        anotherone = input("willst du nochmal spielen? (j/n)")
        if anotherone == "j":
            tries = 0
            randnumber = random.randint(1, 100)
        else:
            break

wins = []
for result in results:
    if result > 0:
        wins.append(result)

print(f"Gespielt: {len(results)}, Gewonnen: {len(wins)}")
if len(wins) > 0:
    print(f"Bestwert: {min(wins)}, Durchschnitt: {sum(wins) / len(wins):.1f} Versuche")
