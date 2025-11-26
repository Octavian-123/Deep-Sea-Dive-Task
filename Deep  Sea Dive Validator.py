

def depthInput():
    depth = int(input("😊 Please enter depth: "))

    return depth

def negativeCheck(depth):

    if (depth < 0):
        
        print("\nError! The value you entered is negative . . .")

        depth = False

        return depth

    return True

def exceedingCheck(depth):

    if (depth > 40):

        print("\nError! The value you entered is above the limit . . .")

        depth = False

        return depth

    return True

def nonNumericCheck(depth):
    pass


def confirmationDisplay(depth):

    if (depth <= 40 and depth >= 0):
        print("😁😁😁😁😁😁😁😁😁😁😁😁😁😁😁😁😁")
        print("Congradulations! Your depth is:", depth)
        print("😁😁😁😁😁😁😁😁😁😁😁😁😁😁😁😁😁")

def main():

    depth = depthInput()

    valid = False
    
    while not valid:

        valid = True
        
        depth = depthInput()

        valid = negativeCheck(depth)
        
    confirmationDisplay(depth)



if (__name__ == "__main__"):

    main()
