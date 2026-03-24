# main.py — Day 7 Hangman (beginner version)
#
# This is the entry point and only logic file for the game.
# It imports art and words from the two helper modules below.
#
# Run from the original/ directory:  python main.py

import random  # built-in module — random.choice() picks a random item from a list

# Import specific names from our helper files.
# 'logo' is the ASCII art title, 'stages' is the list of hangman drawings.
# 'word_list' is the big list of possible words to guess.
from hangman_art import logo, stages, win_art
from hangman_words import word_list


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
# Writing the number 6 once here and naming it MAX_LIVES means we never
# have the number 6 scattered through the code as a "magic number".
# If we ever want 8 lives we change one line, not several.

MAX_LIVES = 6


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def build_display(chosen_word, guessed_letters):
    """
    Build the display string the player sees (e.g. "_ p p _ _").

    For every letter in the chosen word:
      - if the player has already guessed it, show the letter
      - otherwise show an underscore

    This uses a generator expression inside join():
      join() combines a sequence of strings into one string.
      The generator produces one character per letter in chosen_word.
    """
    return "".join(
        letter if letter in guessed_letters else "_" for letter in chosen_word
    )


def prompt_guess(guessed_letters):
    """
    Ask the player for a letter and validate their input.

    Returns the guessed letter (lowercase string), None if they entered a
    duplicate, or the special string "QUIT" if they pressed Ctrl-D (end of input).

    Why a while True loop?
      We keep looping and asking again whenever the input isn't valid.
      The loop only exits via a return statement inside it.
    """
    while True:
        try:
            # .strip() removes accidental spaces; .lower() makes "A" == "a"
            guess = input("Guess a letter: ").strip().lower()
        except EOFError:
            # EOFError is raised when the input stream is closed (e.g. Ctrl-D).
            # Returning "QUIT" lets run_game() exit cleanly instead of crashing.
            return "QUIT"

        # len(guess) != 1 catches empty input and multi-character strings.
        # not guess.isalpha() catches numbers, symbols, and spaces.
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue  # jump back to the top of the while loop and ask again

        # Check for a duplicate guess
        if guess in guessed_letters:
            print(f"You've already guessed {guess}.")
            return None  # signal to the caller: valid input but no action needed

        return guess  # valid new letter — exit the loop and return it


def end_screen(won, chosen_word):
    """
    Show a final summary and wait for the player to press Enter.

    Extracted into its own function so run_game() doesn't have two
    copies of the same logic for win and loss endings.

    Parameters
    ----------
    won         : True if the player guessed the word, False if they ran out of lives
    chosen_word : the secret word, shown in full on the end screen
    """
    if won:
        # win_art lives in hangman_art.py alongside the logo and stages
        print(win_art)
        print(f"The word was: {chosen_word.upper()}")
    else:
        # Print the full hangman (stages[0] = completely drawn)
        print(stages[0])
        print(f"***********************IT WAS {chosen_word.upper()}! YOU LOSE**********************")

    # Wait for the player to press Enter before returning to the menu.
    # input() blocks until Enter is pressed — no timer, no rush.
    input("\nPress Enter to return to menu...")


def run_game():
    """
    Run one complete game of Hangman from start to finish.

    Steps:
      1. Pick a random word.
      2. Show the logo and the blank display.
      3. Loop: ask for a guess, check it, update lives/display, show the hangman.
      4. End when the player wins (no blanks left) or loses (lives reach 0).
      5. Show the end screen and wait for Enter.
    """
    # random.choice() picks one item at random from the list
    chosen_word = random.choice(word_list)

    # A set stores the letters tried so far.
    # Sets have two useful properties:
    #   - They automatically reject duplicates (no extra logic needed).
    #   - Checking "letter in set" is very fast (O(1)) compared to a list.
    guessed_letters = set()

    lives = MAX_LIVES

    # Print the logo art defined in hangman_art.py
    print(logo)

    # Show the word as all underscores at the start
    print(f"Word to guess: {build_display(chosen_word, guessed_letters)}")

    # Main game loop — keep going while the player still has lives
    while lives > 0:
        print(f"****************************{lives}/{MAX_LIVES} LIVES LEFT****************************")

        # Get a validated guess from the player
        guess = prompt_guess(guessed_letters)

        # Player pressed Ctrl-D — exit gracefully without showing an end screen
        if guess == "QUIT":
            print("\nGame ended before completion.")
            return

        # None means the player entered a duplicate — show the hangman again
        # but don't penalise them
        if guess is None:
            print(stages[lives])
            continue

        # Add the new guess to our set
        guessed_letters.add(guess)

        if guess not in chosen_word:
            # Wrong guess — take a life
            lives -= 1
            print(f"You guessed {guess}, that's not in the word. You lose a life.")
        else:
            # Correct guess — positive feedback extracted from archive/Xavier_hangman.py
            print(f"Good job! '{guess}' is in the word.")

        # Rebuild the display to reflect any newly revealed letters
        display = build_display(chosen_word, guessed_letters)
        print(f"Word to guess: {display}")

        # stages[lives] is the hangman drawing matching how many lives remain.
        # More lives = earlier (less drawn) stage.
        print(stages[lives])

        # No underscores left means every letter has been found — player wins
        if "_" not in display:
            end_screen(won=True, chosen_word=chosen_word)
            return

    # The while loop ended because lives reached 0 — player loses
    end_screen(won=False, chosen_word=chosen_word)


# ---------------------------------------------------------------------------
# Entry point guard
# ---------------------------------------------------------------------------
# __name__ equals "__main__" only when this file is run directly.
# If another file imports main.py, run_game() won't fire automatically.
# This is a Python best practice for any file with a runnable function.

if __name__ == "__main__":
    run_game()
