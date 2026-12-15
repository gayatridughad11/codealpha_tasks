import random

words = ["python", "apple", "school", "coding", "planet"]
play_again = "yes"

while play_again == "yes":
    secret_word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong_guesses = 6
    won = False

    print("\nWelcome to Hangman!")

    while wrong_guesses < max_wrong_guesses:
        display = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)
        print("Wrong guesses:", wrong_guesses, "of", max_wrong_guesses)

        guess = input("Guess one letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Good guess!")

            if all(letter in guessed_letters for letter in secret_word):
                print("You win! The word was:", secret_word)
                won = True
                break
        else:
            wrong_guesses += 1
            print("That letter is not in the word.")

    if not won:
        print("\nGame over! The word was:", secret_word)

    play_again = input("\nPlay again? (yes/no): ").lower()

print("Thanks for playing!")
