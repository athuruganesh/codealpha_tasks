import random

def hangman():
    """
    Plays a simple text-based Hangman game.
    """
    word_list = ["PYTHON", "CODING", "PROGRAM", "VARIABLE", "FUNCTION"]
    word = random.choice(word_list).upper()
    word_letters = set(word) # Set of letters in the word
    guessed_letters = set()
    max_incorrect_guesses = 6
    incorrect_guesses = 0
    
    print("===================================")
    print("         WELCOME TO HANGMAN!       ")
    print("===================================")
    print(f"The word has {len(word)} letters.")
    while incorrect_guesses < max_incorrect_guesses and len(word_letters) > 0:
        word_display = [letter if letter in guessed_letters else '_' for letter in word]
        print(f"\nWord: {' '.join(word_display)}")
        print(f"Guessed letters: {' '.join(sorted(list(guessed_letters)))}")
        guesses_left = max_incorrect_guesses - incorrect_guesses
        print(f"Incorrect guesses left: {guesses_left}")
        user_guess = input("Guess a letter: ").upper()
        if len(user_guess) != 1 or not user_guess.isalpha():
            print("Invalid input. Please enter a single letter.")
            continue
        
        if user_guess in guessed_letters:
            print("You already guessed that letter. Try again.")
            continue
        guessed_letters.add(user_guess)
        if user_guess in word_letters:
            print(f"Good guess! '{user_guess}' is in the word.")
            word_letters.remove(user_guess) # Remove from the set of letters to be guessed
        else:
            incorrect_guesses += 1
            print(f"Wrong guess! '{user_guess}' is NOT in the word.")
    print("-----------------------------------")
    if len(word_letters) == 0:
        print(f"🥳 CONGRATULATIONS! You guessed the word: **{word}**")
    else:
        print(f"😞 GAME OVER! You ran out of guesses.")
        print(f"The word was: **{word}**")
    print("-----------------------------------")
hangman()