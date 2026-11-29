
import random

options = ["snake", "water", "gun"]

while True:

    computer = random.choice(options)

    user = input("\nEnter your choice (snake, water, gun): ").lower()

    if user not in options:
        print("Invalid choice! Please enter snake, water or gun.")

    else:
        print("You chose:", user)
        print("Computer chose:", computer)

        if user == computer:
            print("It's a tie!")

        elif (user == "snake" and computer == "water") or \
             (user == "water" and computer == "gun") or \
             (user == "gun" and computer == "snake"):
            print("You win!")

        else:
            print("Computer wins!")

    replay = input("\nDo you want to play again? (yes/no): ").lower()

    if replay != "yes":
        print("Thanks for playing!")
        break
