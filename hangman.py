import random

difficulty = int(input("Enter the 1, 2 or 3:"))

if difficulty == 1:
    max_attempts = 7

elif difficulty == 2:
    max_attempts = 5

else:
    max_attempts = 3

words = ["apple", "mango", "python", "science", "computer"]

hangman = [
"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",

"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",

"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",

"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",

"""
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",

"""
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",

"""
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
"""
]

while True:

    secret_word = random.choice(words)
    print("Hint:", len(secret_word))

    guessed_letters = []
    remaining_attempts = max_attempts
    word_completed = False

    while remaining_attempts > 0:

        guess_letter = input("enter a letter:").lower()

        if len(guess_letter) != 1:
            print("Please enter only one letter.")
            continue

        if not guess_letter.isalpha():
            print("Please enter only alphabets.")
            continue

        if guess_letter in guessed_letters:
            print("you already guessed this letter")
            continue

        guessed_letters.append(guess_letter)

        if guess_letter not in secret_word:
            remaining_attempts -= 1

        word_completed = True

        for letter in secret_word:
            if letter in guessed_letters:
                print(letter, end=" ")
            else:
                print("_", end=" ")
                word_completed = False

        print()

        wrong_guesses = max_attempts - remaining_attempts
        print(hangman[wrong_guesses])

        print("Guessed letters:", end=" ")
        for letter in guessed_letters:
            print(letter, end=" ")
        print()

        print("remaining attempts = ", remaining_attempts)

        if word_completed:
            print("you won")
            break

    if not word_completed:
        print("game over")
        print("the secret word was:", secret_word)

    play_again = input("Play again? (y/n): ").lower()

    if play_again == "n":
        break