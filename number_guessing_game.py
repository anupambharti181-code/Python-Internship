# Number Guessing Game
# Generate a random number between 1 and 10

import random


number = random.randint(1,10)

attempts =0

print("welcome to number guessing game!")

while True:
    guess = int(input("guess a number(1-10):"))
    attempts +=1

    if guess == number:
        print("congratulations! you guessed it.")
        print("total attempts:",attempts)
        break
    elif guess>number:
        print("too high! try again.")
    else:
        print("too low! try again.")    











































