"""
display.py — All visual output for the advanced Hangman game.

This module is responsible for EVERYTHING the player sees:
  - ANSI terminal colors and text formatting
  - The animated typewriter intro
  - Line-by-line animated hangman stage drawing
  - The A–Z letter board showing guess history in color
  - Win and loss screen animations
  - The persistent game state layout

Keeping all display code here (and nowhere else) is called
"separation of concerns" — the game logic in game.py never has to
think about colors or animation timing.  If you wanted to build a
web version of this game, you'd only need to rewrite this one file.
"""

import sys   # sys.stdout lets us print characters without a trailing newline
import time  # time.sleep() pauses execution — the foundation of all animations

from config import (
    TYPING_DELAY,
    STAGE_LINE_DELAY,
    WIN_FRAME_DELAY,
    LOSS_LINE_DELAY,
)


# ---------------------------------------------------------------------------
# ANSI escape codes
# ---------------------------------------------------------------------------
# Terminals understand special character sequences that start with ESC
# (the escape character, written as \033 in Python) followed by [ and a code.
# These tell the terminal to change text color, make it bold, etc.
# \033[0m resets everything back to normal — always finish with RESET.

RED     = "\033[91m"  # bright red    — wrong guesses, game over
GREEN   = "\033[92m"  # bright green  — correct guesses, win screen
YELLOW  = "\033[93m"  # bright yellow — prompts, warnings
CYAN    = "\033[96m"  # bright cyan   — lives counter, stats box
MAGENTA = "\033[95m"  # magenta       — hints
DIM     = "\033[2m"   # dimmed text   — unguessed letters on the board
BOLD    = "\033[1m"   # bold text
RESET   = "\033[0m"   # cancels ALL formatting — always end colored text with this


# ---------------------------------------------------------------------------
# Hangman ASCII art stages
# ---------------------------------------------------------------------------
# STAGES[0] = empty gallows (no wrong guesses yet)
# STAGES[6] = full hangman  (maximum wrong guesses)
#
# r"..." is a "raw string" — backslashes are treated as literal characters,
# not escape sequences.  This prevents \n inside the art from becoming
# a newline accidentally.

STAGES: list[str] = [
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
""",
]

# The ASCII logo — same style as the original version
LOGO: str = r"""
 _
| |
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |
                   |___/
"""

# Win banner — printed inside the win animation
WIN_BANNER: str = f"""
{GREEN}{BOLD}
  +---------------------------+
  |                           |
  |      Y O U   W I N !      |
  |                           |
  +---------------------------+
{RESET}"""


# ---------------------------------------------------------------------------
# Low-level utilities
# ---------------------------------------------------------------------------

def clear_screen() -> None:
    """
    Erase the terminal screen and move the cursor to the top-left.

    \033[2J  — erase the entire screen
    \033[H   — move cursor to row 1, column 1
    flush()  — force the terminal to render immediately
    """
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()


def typewriter(text: str, delay: float = TYPING_DELAY) -> None:
    """
    Print text one character at a time to create a typewriter effect.

    sys.stdout.write() prints without adding a newline.
    sys.stdout.flush() forces the character to appear on screen right away —
    without it, the terminal may buffer output and print everything at once.
    """
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()  # move to the next line once all characters are printed


def pause(seconds: float) -> None:
    """Short alias for time.sleep() — makes calling code more readable."""
    time.sleep(seconds)


# ---------------------------------------------------------------------------
# Logo and intro
# ---------------------------------------------------------------------------

def show_logo_animated() -> None:
    """
    Display the Hangman logo using the typewriter effect.

    Used once on first launch so the intro feels alive.
    For subsequent renders (e.g. before the difficulty menu) use
    show_logo_static() to avoid repeating the animation.
    """
    print(CYAN + BOLD, end="")   # start color (end="" stops print adding a newline)
    typewriter(LOGO, delay=TYPING_DELAY)
    print(RESET, end="")         # restore normal text


def show_logo_static() -> None:
    """Print the logo instantly, with no animation."""
    print(CYAN + BOLD + LOGO + RESET)


# ---------------------------------------------------------------------------
# Hangman stage display
# ---------------------------------------------------------------------------

def _get_stage_index(lives: int, max_lives: int) -> int:
    """
    Map the current number of lives remaining to a stage index.

    We convert 'lives left' into 'wrong guesses so far', then scale
    that onto the range 0 .. len(STAGES)-1 so any difficulty maps
    smoothly to the 7 available stages.

    The leading underscore in _get_stage_index is a Python convention
    meaning "this is an internal helper — callers outside this module
    don't need to call this directly."
    """
    wrong   = max_lives - lives           # how many wrong guesses so far
    max_idx = len(STAGES) - 1            # highest valid index (6)
    # round() distributes stages evenly regardless of how many lives we started with
    return round(wrong / max_lives * max_idx)


def get_stage(lives: int, max_lives: int) -> str:
    """Return the correct stage string for the current lives count (no animation)."""
    return STAGES[_get_stage_index(lives, max_lives)]


def animate_stage(lives: int, max_lives: int) -> None:
    """
    Print the hangman stage line by line with a delay between each line.

    This makes a wrong guess feel more dramatic — the hangman appears
    to be drawn onto the screen rather than snapping into place.
    """
    stage = get_stage(lives, max_lives)
    for line in stage.split("\n"):
        print(RED + line + RESET)
        time.sleep(STAGE_LINE_DELAY)


# ---------------------------------------------------------------------------
# Letter board
# ---------------------------------------------------------------------------

def show_letter_board(guessed_letters: set, chosen_word: str) -> None:
    """
    Print all 26 letters color-coded by their guess status:

      Green  — correctly guessed (letter is in the word)
      Red    — incorrectly guessed (letter is not in the word)
      Dim    — not yet guessed

    This gives the player a full overview of what they've tried so far.
    The board is split into rows of 9 letters to fit comfortably on screen.
    """
    print(f"\n{BOLD}  Letters:{RESET}")
    print("  ", end="")

    for i, letter in enumerate("abcdefghijklmnopqrstuvwxyz"):
        if letter in guessed_letters:
            # Decide color based on whether the guess was correct or wrong
            color = GREEN if letter in chosen_word else RED
            display_char = f"{color}{BOLD}{letter.upper()}{RESET}"
        else:
            # Not yet guessed — show dimmed so it doesn't distract
            display_char = f"{DIM}{letter.upper()}{RESET}"

        print(display_char, end=" ")

        # After every 9th letter, start a new row and re-indent
        if (i + 1) % 9 == 0:
            print("\n  ", end="")

    print()  # final newline after the last row


# ---------------------------------------------------------------------------
# Full game state
# ---------------------------------------------------------------------------

def show_game_state(
    display_word:    str,
    lives:           int,
    max_lives:       int,
    hints_remaining: int,
    guessed_letters: set,
    chosen_word:     str,
    animated_stage:  bool = False,
) -> None:
    """
    Render the complete game board in one call.

    This is called at the start of every turn so the player always sees
    a fresh, consistent layout: lives → hangman → word → letter board → tips.

    animated_stage=True draws the hangman line-by-line (used on a wrong guess).
    animated_stage=False (the default) prints it instantly.

    Taking all values as parameters (instead of using global variables)
    makes this function "pure" — it only depends on what's passed in,
    which makes it easy to test and reason about.
    """
    clear_screen()

    # --- Lives and hints bar ---
    print(f"\n{CYAN}{BOLD}  Lives: {lives}/{max_lives}   Hints: {hints_remaining}/2{RESET}")

    # --- Hangman drawing ---
    if animated_stage:
        # Reveal the stage line by line — runs once, right here, no double render
        stage = get_stage(lives, max_lives)
        for line in stage.split("\n"):
            print(RED + line + RESET)
            time.sleep(STAGE_LINE_DELAY)
    else:
        # Instant render for normal board refreshes
        print(get_stage(lives, max_lives))

    # --- Word display ---
    # Space each character out (joined by two spaces) for readability:
    # "apple" → "a  p  p  l  e"   or   "_ _ _ _ _"
    spaced_word = "  ".join(display_word)
    print(f"  {BOLD}Word:{RESET}  {YELLOW}{BOLD}{spaced_word}{RESET}\n")

    # --- A–Z letter board ---
    show_letter_board(guessed_letters, chosen_word)

    # --- Tip reminders at the bottom ---
    if hints_remaining > 0:
        print(f"\n  {MAGENTA}Type 'hint' to reveal a letter  ({hints_remaining} remaining){RESET}")
    print(f"  {DIM}Type 'quit' to exit{RESET}\n")


# ---------------------------------------------------------------------------
# Win animation
# ---------------------------------------------------------------------------

def win_animation(chosen_word: str) -> None:
    """
    Play a short celebratory animation when the player wins.

    We flash the WIN banner by alternating between showing it and
    clearing the screen three times, then leave it displayed with
    the winning word printed below.
    """
    # Flash the banner 3 times
    for _ in range(3):       # _ is used as the loop variable when we don't need its value
        clear_screen()
        print(WIN_BANNER)
        time.sleep(WIN_FRAME_DELAY)
        clear_screen()
        time.sleep(WIN_FRAME_DELAY * 0.4)  # brief blank gap between flashes

    # Final stable display
    clear_screen()
    print(WIN_BANNER)
    print(f"{GREEN}{BOLD}  The word was:  {chosen_word.upper()}{RESET}\n")


# ---------------------------------------------------------------------------
# Loss animation
# ---------------------------------------------------------------------------

def loss_animation(chosen_word: str) -> None:
    """
    Play a dramatic reveal animation when the player loses.

    Three phases:
      1. The complete hangman drawing appears line by line.
      2. "GAME OVER" types itself out character by character.
      3. The correct word is revealed one letter at a time.
    """
    clear_screen()

    # Phase 1: draw the final hangman stage line by line
    for line in STAGES[-1].split("\n"):  # STAGES[-1] is the last item = fully drawn
        print(RED + line + RESET)
        time.sleep(LOSS_LINE_DELAY)

    # Phase 2: type "GAME OVER" dramatically
    pause(0.8)
    typewriter(f"\n  {RED}{BOLD}G A M E   O V E R{RESET}\n", delay=0.09)

    # Phase 3: reveal each letter of the answer one at a time
    pause(1.0)
    print(f"\n{YELLOW}{BOLD}  The word was:{RESET} ", end="")
    for letter in chosen_word.upper():
        sys.stdout.write(f"{RED}{BOLD}{letter}{RESET}")
        sys.stdout.flush()
        time.sleep(0.13)
    print("\n")


# ---------------------------------------------------------------------------
# Stats display
# ---------------------------------------------------------------------------

def show_stats(stats) -> None:
    """
    Print the player's all-time statistics in a formatted box.

    'stats' is a PlayerStats instance from stats.py.
    The :<12 inside the f-string is a format specifier that left-aligns
    the value and pads it to 12 characters wide — keeping the box edges
    lined up regardless of how large the numbers get.
    """
    print(f"""
{CYAN}{BOLD}  ┌─────────────────────────────────┐
  │          YOUR STATS             │
  ├─────────────────────────────────┤
  │  Games played  : {stats.total_games:<14} │
  │  Wins          : {stats.wins:<14} │
  │  Losses        : {stats.losses:<14} │
  │  Win rate      : {f"{stats.win_rate:.1f}%":<14} │
  │  Current streak: {stats.current_streak:<14} │
  │  Best streak   : {stats.best_streak:<14} │
  └─────────────────────────────────┘{RESET}
""")
