import random

# Predefined word list
words = ["apple", "mango", "chair", "grape", "table"]
word = random.choice(words)

# Game variables
guessed_letters = []
attempts = 6

print("=== Welcome to Hangman Game ===")

while attempts > 0:
    # Show progress
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    print("\nWord:", display)

    # Take input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one letter")
        continue

    # Check guess
    if guess in guessed_letters:
        print("Already guessed")
    elif guess in word:
        guessed_letters.append(guess)
        print("Correct ✅")
    else:
        attempts -= 1
        print("Wrong ❌ Attempts left:", attempts)

    # Win check
    if all(letter in guessed_letters for letter in word):
        print("\n🎉 You win! Word was:", word)
        break

# Lose check
if attempts == 0:
    print("\n😢 Game Over! Word was:", word)