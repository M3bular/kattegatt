# Uppgift 4
import random as rnd
val=["sten","sax","påse"]
dator=val[rnd.randint[0,2]]
counterdator=0
counteruser=0
while True:
    user=input("Vilket move gör du?")
    if user not in val:
        print("jag kan inte göra nathan")
        continue
    elif user == "sten" and dator =="påse":
        counterdator+=1
    elif user == "sax" and dator =="sten":
        counterdator+=1
    elif user == "påse" and dator =="sax":
        counterdator+=1
    elif user == dator:
        rnd.randint(0,1)
    else:
        counteruser+=1
    if counteruser or counterdator ==3:
        print(work in progress)