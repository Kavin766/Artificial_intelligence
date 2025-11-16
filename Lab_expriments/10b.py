import random

def get_computer_choice():
    """Randomly select Rock, Paper, or Scissors for the computer."""
    choices = ['Rock', 'Paper', 'Scissors']
    return random.choice(choices)

def determine_winner(player_choice, computer_choice):
    """Determine the winner of the game."""
    if player_choice == computer_choice:
        return "It's a tie!"
    elif (player_choice == 'Rock' and computer_choice == 'Scissors') or \
         (player_choice == 'Paper' and computer_choice == 'Rock') or \
         (player_choice == 'Scissors' and computer_choice == 'Paper'):
        return "You win!"
    else:
        return "You lose!"

def play_game():
    """Main function to run the Rock, Paper, Scissors game."""
    print("Welcome to Rock, Paper, Scissors!")
    print("Enter your choice (Rock, Paper, Scissors). Type 'exit' to quit.")
    while True:
        player_choice = input("Your choice: ").capitalize()
        if player_choice == 'Exit':
            print("Thanks for playing!")
            break
        elif player_choice not in ['Rock', 'Paper', 'Scissors']:
            print("Invalid choice! Please select Rock, Paper, or Scissors.")
            continue
        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")
        result = determine_winner(player_choice, computer_choice)
        print(result)

if __name__ == "__main__":
    play_game()