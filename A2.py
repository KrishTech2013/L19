import random

while True:
    possible_Actions = ['rock','paper','scissors']
    Computer_Choice = random.choice(possible_Actions)
    Player_Choice = str(input("Enter your choice rock, paper or scissors: ").lower())

    print(f"You choose {Player_Choice} and the computer choose {Computer_Choice} So,",end = " ")

    if Computer_Choice == "rock" and Player_Choice == "rock":
        print("It is draw")
    if Computer_Choice == "rock" and Player_Choice == "paper":
        print("You won")
    if Computer_Choice == "rock" and Player_Choice == "scissors":
        print("Computer won")
    if Computer_Choice == "paper" and Player_Choice == "paper":
        print("It is draw")
    if Computer_Choice == "paper" and Player_Choice == "scissors":
        print("You won")
    if Computer_Choice == "paper" and Player_Choice == "rock":
        print("Computer won")
    if Computer_Choice == "scissors" and Player_Choice == "scissors":
        print("It is draw")
    if Computer_Choice == "scissors" and Player_Choice == "rock":
        print("You won")
    if Computer_Choice == "scissors" and Player_Choice == "paper":
        print("Computer won")
    Yes_or_No = input("Do you want to play again(y/n): ")
    if Yes_or_No != 'y':
        break
    

