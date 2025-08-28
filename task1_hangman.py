import random

def hangman():
    # Small list of predefined words
    words = ["apple", "table", "chair", "python", "happy"]
    
    # Randomly select a word
    word = random.choice(words)
    
    # Track guessed letters and incorrect attempts
    guessed = []
    attempts_left = 6
    word_display = ["_"] * len(word)

    print("Welcome to Hangman!")
    print("Guess the word letter by letter.")
    print("You have 6 incorrect guesses allowed.")
    print(" ".join(word_display))

    while attempts_left > 0 and "_" in word_display:
        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet letter.")
            continue

        if guess in guessed:
            print("You already guessed that letter!")
            continue

        guessed.append(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
            # Update display
            for i, letter in enumerate(word):
                if letter == guess:
                    word_display[i] = guess
        else:
            attempts_left -= 1
            print(f"Wrong guess! '{guess}' is not in the word.")
            print(f"Attempts left: {attempts_left}")

        print(" ".join(word_display))

    if "_" not in word_display:
        print("Congratulations! You guessed the word:", word)
    else:
        print("Out of attempts! The word was:", word)

# Run the game
hangman()