import random

# Generate a random number between 1 and 100
ans = random.randint(1,100)

print("Guess an integer between 1 and 100")

# Handle invalid user input as well as inputs going less than 0 or more than 100
try:
    while True:
        # Ask for user input
        guess = int(input())
        if ans > guess and guess >= 0:
            print("Higher")
        elif ans < guess and guess <= 100:
            print("Lower")
        elif ans == guess:
            print("You got it correct")
            break
        else:
            print("Enter an integer between 1 and 100")
        
except:
    print("That is not a valid input. Enter an integer between 1 and 100")