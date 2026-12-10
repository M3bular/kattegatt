# Uppgift 2
import random as rnd

namn = ("david", "leo", "anes", "melvin")

print(len(namn))
while True:
    val = str(input("vad är ditt val att göra? (1 tärning 2 2 tärning 3 namn 4 sluta)"))
    if val not in ("1", "2", "3", "4"):
        print("")
        continue
    elif val == "1":
        tärning = rnd.randint(1, 6)
        print(tärning)
    elif val == "2":
        ttärning = (rnd.randint(1, 6), rnd.randint(1, 6))
        print(ttärning)
    elif val == "3":
        namn = ("david", "leo", "anes", "melvin")
        print(namn[rnd.randint(0, len(namn) - 1)])
    elif val == "4":
        break
