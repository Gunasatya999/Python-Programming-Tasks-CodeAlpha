"""A small terminal version of the classic Hangman game."""

import random

WORDS = ("apple", "tiger", "chair", "planet", "python", "garden", "guitar")
HANGMAN = (
    "\n +---+\n |   |\n     |\n     |\n     |\n     |\n=======",
    "\n +---+\n |   |\n O   |\n     |\n     |\n     |\n=======",
    "\n +---+\n |   |\n O   |\n |   |\n     |\n     |\n=======",
    "\n +---+\n |   |\n O   |\n/|   |\n     |\n     |\n=======",
    "\n +---+\n |   |\n O   |\n/|\\  |\n     |\n     |\n=======",
    "\n +---+\n |   |\n O   |\n/|\\  |\n/    |\n     |\n=======",
    "\n +---+\n |   |\n O   |\n/|\\  |\n/ \\  |\n     |\n=======",
)


def masked_word(word: str, guesses: set[str]) -> str:
    """Return the word with unguessed letters hidden."""
    return " ".join(letter if letter in guesses else "_" for letter in word)


def play_game() -> None:
    word = random.choice(WORDS)
    guesses: set[str] = set()
    mistakes = 0

    while mistakes < len(HANGMAN) - 1:
        print(HANGMAN[mistakes])
        print("\nWord:", masked_word(word, guesses))
        print("Guessed letters:", " ".join(sorted(guesses)) or "None")

        if all(letter in guesses for letter in word):
            print("\nCongratulations — you guessed the word!")
            return

        guess = input("Guess one letter: ").lower().strip()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabetic letter.")
            continue
        if guess in guesses:
            print("You already guessed that letter.")
            continue

        guesses.add(guess)
        if guess not in word:
            mistakes += 1
            print("That letter is not in the word.")

    print(HANGMAN[-1])
    print(f"\nGame over. The word was: {word}")


def main() -> None:
    print("=" * 35)
    print("         Welcome to Hangman")
    print("=" * 35)
    while True:
        play_game()
        if input("\nPlay again? (yes/no): ").lower().strip() not in {"yes", "y"}:
            print("Thanks for playing!")
            return


if __name__ == "__main__":
    main()
