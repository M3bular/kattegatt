# Uppgift 3
import random as rnd

while True:
    anvtal = 101
    tal = rnd.randint(1, 100)
    counter = 7
    print(tal)
    while counter != 0:
        if tal == anvtal:
            print(f"Du hade rätt svar på {8-counter} antal gissningar")
            break
        anvtal = int(input(f"vad gissar du på? du har {counter} gissningar kvar"))
        counter -= 1
    if anvtal != tal:
        print("du klarade inte det")
    speligen = str.lower(input("vill du spela igen? (Y/N)"))
    if speligen != "y":
        break
