import random

rounds = 0

print("Welcome to Craps! Type ROLL to begin.")

while True:
    user = input("Type ROLL to roll the dice or QUIT to exit: ")
    user = user.upper()

    if user == "QUIT":
        break

    elif user == "ROLL":
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)

        total = dice1 + dice2

        print("Dice 1:", dice1)
        print("Dice 2:", dice2)
        print("Total:", total)

        rounds += 1

        if total == 7 or total == 11:
            print("You win!")
            break

        elif total == 2 or total == 3 or total == 12:
            print("You lose!")
            break

        else:
            print("Next round!")

    else:
        print("Invalid input. Please type ROLL or QUIT.")

print("Total number of rounds played:", rounds)