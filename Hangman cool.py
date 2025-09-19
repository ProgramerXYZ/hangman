import random
# Importing_words
from hangman_words import word as words
# Importing_stages_of_hangman_and_logo_of_hangman
from hangman_art import stages as stage , logo as hangman
# Name
Name = input('What is your name?\n')
# import clear
import os
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# devloper_mode
devloper_mode = input('Enter password to enter devloper mode or press enter to start.\n').lower()

# How_to_play_hamgman
how_to_play = input('Type "Yes" to know how to play Hangman.').lower()

if how_to_play == "yes":
    print(f'''Hangman is a word-guessing game. Here's how to play:
    1. A secret word is chosen randomly from a list of words.
    2. The player's objective is to guess the letters in the word.
    3. The player inputs a letter as a guess.
    4. If the letter is in the word, it is revealed in its correct position(s).
    5. If the letter is not in the word, the player loses a life.
    6. The player has 6 lives to guess all the letters in the word.
    7. If the player guesses all the letters before running out of lives, they win!
    8. If the player runs out of lives before guessing all the letters, they lose.

    Are you ready to play Hangman {Name}? Let's begin!''')

play_again_true_or_false = "no"
stages = stage
# printing hangman art
print(hangman)
word_list = words
while not play_again_true_or_false == "yes":
    # Choosing a random word
    random_w = random.choice(word_list)
    r_w_length = len(random_w)
    # Creating blanks
    display = []
    for _ in range(len(random_w)):
        display += "_"
    if devloper_mode == 'dev':
        print(random_w)
    print(display)

    # Getting user's guesses and checking them
    game_over = False
    lives = 6
    while not game_over:
        guess = input('Enter the letter that you have guessed: ').lower()
        
        if guess in display:
            print(f"You've already guessed '{guess}' ")
        
        for p in range(len(random_w)):
            letter_ = random_w[p]
            if letter_ == guess:
                display[p] = letter_
        print(display)


        if guess not in random_w:
            lives -= 1
            print(f"You guessed {guess}, that is not in the word. You lose a life.")
            if lives == 0:
                game_over = True
                print('You lose')

        if '_' not in display:
            game_over = True
            print(f'Game Over\nYou Win {Name}')

        print(stages[lives])
        if game_over == True:
            play_again_true_or_false = str(input("Do tou wana play again.\n yes/no"))
        elif play_again_true_or_false == "yes":
            clear()
print(f'Thanks for playing {Name}')