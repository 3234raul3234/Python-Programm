"""Zahlenraten – Version 1: Grundspiel (eine Runde, feste Schwierigkeit)."""
import random

MAX_NUMBER = 100
TRIES = 7


def hint(guess, secret):
    """Vergleicht den Tipp mit der Geheimzahl."""
    if guess < secret:
        return "zu klein"
    elif guess > secret:
        return "zu gross"
    else:
        return "richtig"


def play_round():
    """Spielt eine Runde. Gibt die Anzahl Versuche zurück, 0 heisst verloren."""
    secret = random.randint(1, MAX_NUMBER)
    print(f"Ich denke an eine Zahl von 1 bis {MAX_NUMBER}.")

    for attempt in range(1, TRIES + 1):
        guess = int(input(f"Versuch {attempt}/{TRIES}: "))
        result = hint(guess, secret)
        if result == "richtig":
            print(f"Richtig! Du hast {attempt} Versuche gebraucht.")
            return attempt
        print(f"{guess} ist {result}.")

    print(f"Leider verloren. Die Zahl war {secret}.")
    return 0


if __name__ == "__main__":
    play_round()
    