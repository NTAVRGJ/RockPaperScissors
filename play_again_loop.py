def ask_play_again():
    valid_responses = {'yes': 'yes', 'y': 'yes', 'no': 'no', 'n': 'no'}
    while True:
        play_again = input("Do you want to play again? (yes/y or no/n): ").lower()
        if play_again in valid_responses:
            return valid_responses[play_again]
        else:
            print("Sorry, please enter a valid response (yes/y or no/n).")
        

ask_play_again()