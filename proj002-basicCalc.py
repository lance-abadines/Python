print("Enter two integers: ")

# Runs a loop to make sure user enters two integers in case they try to
# put inputs of other type
while True:
    try:
        num1 = int(input())
        num2 = int(input())
        break
    except:
        print("Enter an integer")

print("Select an operation:\nType 1 for Addition\nType 2 for Subtraction\n" \
"Type 3 for Multiplication\nType 4 for Division")

# Runs a loop to make sure user enters an integer between 1 and 4 and
# tries again if they put an invalid input
while True:
    try:
        oper = int(input())

        # Scans for user input whether they want to add, subtract, multiply,
        # or divide the two integers
        match oper:
            case 1:
                print("The answer is", num1 + num2)
                break
            case 2:
                print("The answer is", num1 - num2)
                break
            case 3:
                print("The answer is", num1 * num2)
                break
            case 4:
                print("The answer is", num1/num2)
                break

            # Default case if they input an integer less than 1 or greater
            # than 4
            case _:
                print("Enter an integer between 1 and 4")
        
    except:
        print("Enter an integer between 1 and 4")