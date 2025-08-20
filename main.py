import random

valid_choices = ["rock", "paper", "scissors"]

from winner_logic import determine_winner

from player_input import get_user_input

from computer import get_computer_choice

from play_again_loop import ask_play_again

EMOJI_MAP = {'rock' : '✊', "paper" : '👋', 'scissors' : '✌️'}

def get_emoji(choice):
    return EMOJI_MAP.get(choice)

def welcome_user():
    print("Welcome to Rock, Paper, Scissors!")


welcome_user()

play_again = 'yes'

player_score = 0
computer_score = 0

while play_again == 'yes':
    user_choice = get_user_input(valid_choices)

    print(f"You chose: {get_emoji(user_choice)}")

    computer_choice = get_computer_choice(valid_choices)

    print(f"Computer chose: {get_emoji(computer_choice)}")



    result = determine_winner(user_choice, computer_choice)

    print(result)

    if result == "You win!":
        player_score += 1
    elif result == "You lose!":
        computer_score += 1
    


    play_again = ask_play_again()
    if play_again == 'yes':
        continue
    if play_again == 'no':
        break

print('Thank you for playing')
print(f"Your score: {player_score}\nComputer score: {computer_score}")