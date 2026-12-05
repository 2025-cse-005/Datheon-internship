# Hangman Game - Datheon Task 1

import random

# gallows drawings, one for every mistake (0 to 6)
pictures = [
    " +---+\n |   |\n     |\n     |\n     |\n=======",
    " +---+\n |   |\n O   |\n     |\n     |\n=======",
    " +---+\n |   |\n O   |\n |   |\n     |\n=======",
    " +---+\n |   |\n O   |\n/|   |\n     |\n=======",
    " +---+\n |   |\n O   |\n/|\\  |\n     |\n=======",
    " +---+\n |   |\n O   |\n/|\\  |\n/    |\n=======",
    " +---+\n |   |\n O   |\n/|\\  |\n/ \\  |\n=======",
]


# get words from words.txt, if the file is missing use my own list
def get_words():
    my_words = ["python", "computer", "keyboard", "program", "network", "student"]
    try:
        file = open("words.txt")
    except FileNotFoundError:
        return my_words

    words = []
    for line in file:
        word = line.strip().lower()
        if word.isalpha() and word.isascii() and len(word) >= 3:
            words.append(word)
    file.close()

    if len(words) == 0:
        return my_words
    return words


# show the guessed letters and hide the rest with _
def show_word(word, guessed):
    result = ""
    for letter in word:
        if letter in guessed:
            result = result + letter.upper() + " "
        else:
            result = result + "_ "
    return result


def play(word):
    guessed = set()
    wrong = 0

    while wrong < 6:
        print(pictures[wrong])
        print("\nWord:", show_word(word, guessed))
        print("You already tried:", " ".join(sorted(guessed)))
        print("Chances left:", 6 - wrong)

        letter = input("Guess a letter: ").strip().lower()

        # only one english letter is allowed
        if len(letter) != 1 or not letter.isalpha() or not letter.isascii():
            print("Please type just one letter.")
            continue

        # repeated letter, so no penalty
        if letter in guessed:
            print("You already tried that one.")
            continue

        guessed.add(letter)

        if letter in word:
            print("Nice, that's correct!")
        else:
            print("Oops, wrong guess.")
            wrong = wrong + 1

        # check if all letters are found
        if "_" not in show_word(word, guessed):
            print("\nYou win! The word was", word.upper())
            return

    print(pictures[wrong])
    print("\nGame over! The word was", word.upper())


def main():
    print("--- Welcome to Hangman ---")
    words = get_words()
    again = "y"

    while again == "y":
        play(random.choice(words))
        again = input("\nPlay again? (y/n): ").strip().lower()

    print("Bye, thanks for playing!")


if __name__ == "__main__":
    main()