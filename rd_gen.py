# Made by Minesian

import random
# Generator
def rdgen():

    randlist  = []

    # invalid inputs for c
    try:
        c = int(input("How many random numbers? (positive integer): "))
    except ValueError:
        print("Invalid input. Enter a positive integer.")
        return

    if c <= 0:
        print("Invalid input.")
        return
    
    iof = input("Integers only or floats? (i/f): ").lower()

    # integer lists
    if iof == "i":

        try:
            s = int(input("Lowest possible number: "))
            h = int(input("Highest possible number: "))
        except ValueError:
            print("Invalid input.")
            return

        if s > h:
            print("Lowest number cannot be higher than highest number.")
            return

        for i in range(0, c):
            randlist.append(random.randint(s, h))

        return randlist

    # float lists
    elif iof == "f":

        try:
            s = float(input("Lowest possible number: "))
            h = float(input("Highest possible number: "))
        except ValueError:
            print("Invalid input.")
            return

        if s > h:
            print("Lowest number cannot be higher than highest number.")
            return

        for i in range(0, c):
            randlist.append(random.uniform(s, h))

        return randlist

    else:
        print("Invalid input.")
        return

#replay
running = True

while running:

    result = rdgen()
    if result is not None:
        print(result)

    while True:

        redo = input("Replay? (y/n): ").lower()

        if redo == "y":
            break

        elif redo == "n":
            print("Done.")
            print("Wanna sort the list?")
            print("Visit https://github.com/Minesian/Analytics-Calculator/tree/main")
            running = False
            break

        else:
            print("Invalid input. Enter 'y' or 'n'.")
