import random

print("Welcome to the guessing game!")
print("Enter the guess from 1 to 10")
Number = random.randint(1,11)

while True:
    Guess = int(input("Enter your guess: "))
    if Guess == Number:
        break
    else:
        print("Not quite right. Try again!")
print("You win!!")
print("The number is",Number)