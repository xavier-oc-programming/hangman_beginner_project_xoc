"""
game.py — Core game logic for the advanced Hangman game.

All the rules of Hangman live here:
  - Tracking which letters have been guessed
  - Checking guesses against the secret word
  - Managing lives and hints
  - Deciding when the game is won or lost

The HangmanGame class is designed so that all visual output goes through
display.py — game.py figures out WHAT happened, display.py decides HOW
to show it.  This is called the "separation of concerns" principle.
"""

import random                         # needed by use_hint() to pick a random letter
from enum import Enum                 # Enum for strongly-typed result values

from config import DIFFICULTY_SETTINGS, MAX_HINTS
import display                        # the display module handles all visual output


# ---------------------------------------------------------------------------
# GameResult enum
# ---------------------------------------------------------------------------
# Returning a GameResult value instead of a plain string means the caller
# can't accidentally receive a typo like "winn" — the Enum only has three
# valid values, and the interpreter will raise an error for anything else.

class GameResult(Enum):
    WIN  = "win"
    LOSS = "loss"
    QUIT = "quit"


# ---------------------------------------------------------------------------
# HangmanGame class
# ---------------------------------------------------------------------------

class HangmanGame:
    """
    Represents one complete round of Hangman.

    All state for a single game (the word, guessed letters, lives remaining)
    lives inside this object.  Creating a new HangmanGame instance resets
    everything — there's no leftover data from a previous round.

    This is one of the key advantages of OOP: related data and behaviour
    are bundled together and isolated from the rest of the program.
    """

    def __init__(self, word: str, difficulty) -> None:
        """
        Set up a fresh game.

        Parameters
        ----------
        word       : the secret word the player must guess (already lowercase)
        difficulty : a Difficulty enum value (EASY, MEDIUM, or HARD)
        """
        self.word             = word

        # A set stores each letter the player has tried.
        # We use a set (not a list) for two reasons:
        #   1. Sets automatically reject duplicates — no extra logic needed.
        #   2. 'letter in set' is O(1) (instant), while 'letter in list' is O(n).
        self.guessed_letters: set[str] = set()

        # Look up the starting lives for this difficulty from the config table
        self.max_lives: int  = DIFFICULTY_SETTINGS[difficulty]["lives"]
        self.lives: int      = self.max_lives

        # Each game starts with the full hint allowance
        self.hints_remaining: int = MAX_HINTS

    # -----------------------------------------------------------------------
    # Properties
    # -----------------------------------------------------------------------
    # Properties are methods decorated with @property so they can be accessed
    # like attributes (no parentheses).  They recompute their value every time
    # they are accessed, always reflecting the current game state.

    @property
    def display_word(self) -> str:
        """
        The word as the player sees it.

        Correctly guessed letters are shown; everything else is an underscore.
        Example: if the word is "python" and the player has guessed p, t, n:
                 "p _ t _ _ n"
        """
        # Generator expression inside join():
        #   for each letter in the word, use the letter if it's been guessed,
        #   otherwise use "_".  Join them into one string with no separator.
        return "".join(
            letter if letter in self.guessed_letters else "_"
            for letter in self.word
        )

    @property
    def is_won(self) -> bool:
        """True when every letter in the word has been guessed (no _ left)."""
        return "_" not in self.display_word

    @property
    def is_over(self) -> bool:
        """True when the game has ended — either by winning or running out of lives."""
        return self.is_won or self.lives <= 0

    # -----------------------------------------------------------------------
    # Player actions
    # -----------------------------------------------------------------------

    def guess(self, letter: str) -> str:
        """
        Process a single letter guess and return an outcome string.

        Return values:
          "already_guessed" — this letter was tried before
          "correct"         — letter is in the word
          "wrong"           — letter is not in the word (costs a life)
        """
        # Check for a repeat before adding to the set
        if letter in self.guessed_letters:
            return "already_guessed"

        # Record the new guess
        self.guessed_letters.add(letter)

        if letter in self.word:
            return "correct"
        else:
            self.lives -= 1   # deduct a life for a wrong guess
            return "wrong"

    def use_hint(self) -> str | None:
        """
        Reveal one random letter that is in the word but not yet guessed.

        Returns the revealed letter (already added to guessed_letters so the
        board updates automatically), or None if:
          - no hints are remaining, or
          - every letter in the word has already been found

        'str | None' as the return type means "this can return a string OR None".
        This is called a "union type" and was introduced in Python 3.10.
        """
        if self.hints_remaining <= 0:
            return None

        # Build a list of letters that are in the word but still hidden
        hidden_letters = [
            letter for letter in self.word
            if letter not in self.guessed_letters
        ]

        if not hidden_letters:
            return None  # nothing left to reveal

        self.hints_remaining -= 1

        # Pick one hidden letter at random and reveal it
        hint_letter = random.choice(hidden_letters)
        self.guessed_letters.add(hint_letter)
        return hint_letter

    # -----------------------------------------------------------------------
    # Main game loop
    # -----------------------------------------------------------------------

    def play(self) -> GameResult:
        """
        Run the interactive game loop for one complete round.

        Returns a GameResult enum value so the caller (main.py) knows
        whether to record a win, a loss, or ignore the result (quit).

        The loop structure:
          1. Show the board.
          2. Get input.
          3. Validate input.
          4. Process the guess (or special command).
          5. Check if the game is over.
          6. Repeat.
        """
        # Keep looping until is_over becomes True.
        # The board is always drawn at the TOP of each iteration so the player
        # always starts a fresh, clean turn — old messages are wiped automatically.
        while not self.is_over:

            # ---- Draw a clean board before asking for input ---------------
            display.show_game_state(
                self.display_word,
                self.lives,
                self.max_lives,
                self.hints_remaining,
                self.guessed_letters,
                self.word,
            )

            # Read input — strip() removes leading/trailing whitespace,
            # lower() normalises to lowercase so "A" and "a" are treated the same
            raw = input(
                f"{display.YELLOW}  Guess a letter: {display.RESET}"
            ).strip().lower()

            # ---- Special commands ----------------------------------------

            if raw == "quit":
                return GameResult.QUIT

            if raw == "hint":
                revealed = self.use_hint()
                if revealed is None:
                    print(f"{display.MAGENTA}  No hints remaining!{display.RESET}")
                else:
                    print(
                        f"{display.MAGENTA}  Hint: '{revealed}' "
                        f"is in the word!{display.RESET}"
                    )
                # Pause briefly so the player can read the message, then
                # continue — the top of the loop will clear and redraw cleanly
                display.pause(2.0)
                continue

            # ---- Input validation ----------------------------------------
            # We only accept a single alphabetic character.
            # len(raw) != 1 catches empty input and multi-character strings.
            # not raw.isalpha() catches numbers and symbols.

            if len(raw) != 1 or not raw.isalpha():
                print(
                    f"{display.YELLOW}  Please enter a single letter.{display.RESET}"
                )
                display.pause(1.5)
                continue  # loop top clears and redraws

            # ---- Process the guess ---------------------------------------

            outcome = self.guess(raw)

            if outcome == "already_guessed":
                print(
                    f"{display.YELLOW}  You already guessed '{raw}'.{display.RESET}"
                )
                display.pause(2.0)
                # continue to top of loop — board will be redrawn cleanly

            elif outcome == "correct":
                # Redraw immediately so the new letter is revealed before the message
                display.show_game_state(
                    self.display_word, self.lives, self.max_lives,
                    self.hints_remaining, self.guessed_letters, self.word,
                )
                print(f"{display.GREEN}  '{raw}' is in the word!{display.RESET}")
                display.pause(2.5)

            elif outcome == "wrong":
                # animated_stage=True draws the hangman line-by-line inside
                # show_game_state — one clear, one render, no double drawing
                display.show_game_state(
                    self.display_word, self.lives, self.max_lives,
                    self.hints_remaining, self.guessed_letters, self.word,
                    animated_stage=True,
                )
                print(
                    f"{display.RED}  '{raw}' is not in the word. "
                    f"You lose a life.{display.RESET}"
                )
                display.pause(2.5)

        # ---- Determine and return the final result -----------------------

        if self.is_won:
            display.win_animation(self.word)
            return GameResult.WIN
        else:
            display.loss_animation(self.word)
            return GameResult.LOSS
