def determine_winner(user_choice, computer_choice):
    result = ''
    if computer_choice == user_choice:
        result = "Draw!"
    elif computer_choice == "scissors" and user_choice == 'rock':
        result = "You win!"
    elif computer_choice == "paper" and user_choice == "scissors":
        result = "You win!"
    elif computer_choice == "rock" and user_choice == "paper":
        result = "You win!"
    else:
        result = "You lose!"
    return result