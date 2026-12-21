# Made by Minesian

import random
# Generator
def rdgen():

    list  = []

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
        except ValueError:
            print("Invalid input.")
            return
        
        try:
            h = int(input("Highest possible number: "))
        except ValueError:
            print("Invalid input.")
            return

        for i in range(0, c):
            list.append(random.randint(s, h))

        return list

    # float lists
    elif iof == "f":

        try:
            s = float(input("Lowest possible number: "))
        except ValueError:
            print("Invalid input.")
            return
        
        try:
            h = float(input("Highest possible number: "))
        except ValueError:
            print("Invalid input.")
            return

        for i in range(0, c):
            list.append(random.uniform(s, h))

        return list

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
