import random

def rock_paper_scissors():
    choices = ["rock", "paper", "scissors"]

    while True:
        user = input("\nEnter rock, paper, or scissors: ")

        if user not in choices:
            print("Invalid choice! Try again.")
            continue

        computer = random.choice(choices)
        print("Computer chose:", computer)

        if user == computer:
            print("It's a tie!")
        elif (user == "rock" and computer == "scissors") or \
             (user == "paper" and computer == "rock") or \
             (user == "scissors" and computer == "paper"):
            print("You win!")
        else:
            print("You lose!")

        again = input("Play again? (yes/no): ")
        if again != "yes":
            break


def dice_roll():
    while True:
        input("\nPress Enter to roll the dice...")
        dice = random.randint(1, 6)
        print("You got:", dice)

        again = input("Roll again? (yes/no): ")
        if again != "yes":
            break


def main():
    while True:
        print("\nGAME MENU")
        print("1. Rock Paper Scissors")
        print("2. Dice Roll")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            rock_paper_scissors()
        elif choice == "2":
            dice_roll()
        elif choice == "3":
            print("Thanks!")
            break
        else:
            print("Invalid choice! Try again.")


main()