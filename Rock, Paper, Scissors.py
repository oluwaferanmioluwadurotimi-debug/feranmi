import random

def action():
    while True:
        
        choices = ["rock", "paper", "scissors"]

        player1 = random.choice(choices)

        player2 = input("choose rock, paper, or scissors or q to quit: ").lower()

        if player2 == "q":
            print("Thanks for playing. Goodbye!")
            break

        if player2 not in choices:
            print("Invalid choice. please choose rock, paper, scissors.")
            return

        print("Player 1 chose:", "player1")
        print("You chose:", "player2")

        if player2 == player1:
            print("It's a draw!")

        elif player2 == "rock" and player1 == "scissors":
            print("You win!")

        elif player2 == "paper" and player1 == "rock":
            print("You win!")

        elif player2 == "scissors" and player1 == "paper":
            print("You win!")

        else:
            print("Player 1", "win!")
        
action()
        
