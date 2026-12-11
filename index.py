import random

randnumber = random.randint(1, 100)
usernumb = 0

while usernumb != randnumber:
    while True:
        try:
            usernumb = int(input("Was ist deine Zahl? "))
            break
        except ValueError:
            print("Bitte geben Sie eine Zahl von 1-100 ein!")

    if randnumber > usernumb:
        print("Zu klein")
    elif randnumber < usernumb:
        print("Zu gross")
    else:
        print("Perfekt, du hast die richtige Zahl getippt!")