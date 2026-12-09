import random

words = ["python", "coding", "laptop", "screen", "intern"]
secret_word = random.choice(words)
guessed_letters = []
incorrect_guesses = 0
max_incorrect = 6

print("Welcome to Hangman!")

while incorrect_guesses < max_incorrect:
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word.strip())
    print("Wrong guesses left:", max_incorrect - incorrect_guesses)

    if "_" not in display_word:
        print("Congratulations! You guessed the word:", secret_word)
        break

    guess = input("Guess a single letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one valid letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess not in secret_word:
        incorrect_guesses += 1
        print("Wrong guess!")

if incorrect_guesses == max_incorrect:
    print("\nGame Over! The word was:", secret_word)
