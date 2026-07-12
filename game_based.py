import random

# Predefined list of 5 words
words = ["apple", "house", "water", "table", "chair"]

# Randomly select a word
word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_incorrect = 6

# Display hidden word
display = ["_"] * len(word)

print("Welcome to Hangman!")
print("Word:", " ".join(display))

while incorrect_guesses < max_incorrect and "_" in display:
    guess = input("\nEnter a letter: ").lower()

    if len(guess) != 1:
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
        print("Correct!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")
        print("Remaining attempts:", max_incorrect - incorrect_guesses)

    print("Word:", " ".join(display))

# End of game
if "_" not in display:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over! The word was:", word)