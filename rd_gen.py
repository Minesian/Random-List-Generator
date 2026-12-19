import random
def rdgen():

    list  = []

    try:
        c = int(input("How many random numbers? (positive integer): "))
    except ValueError:
        print("Invalid input. Enter a positive integer.")
        return
    
    iof = input("Integers only or floats? (i/f): ").lower()

    if iof == "i":

        s = int(input("Lowest possible number: "))
        h = int(input("Highest possible number: "))

        for i in range(0, c):
            list.append(random.randint(s, h))

        return list

    elif iof == "f":

        s = float(input("Lowest possible number: "))
        h = float(input("Highest possible number: "))

        for i in range(0, c):
            list.append(random.uniform(s, h))

        return list

    else:
        print("Invalid input.")
        return
    
    return str("Wanna sort the list?"), str("Visit https://github.com/Minesian/Analytics-Calculator/tree/main")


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
            running = False
            break

        else:
            print("Invalid input. Enter 'y' or 'n'.")
