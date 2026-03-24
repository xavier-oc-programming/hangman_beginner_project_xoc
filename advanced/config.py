"""
config.py — Central configuration for the advanced Hangman game.

Keeping every setting in one place means you only need to change
a single number here to affect the whole program — no hunting through
multiple files.  This pattern is called a "single source of truth."
"""

from enum import Enum    # Enum lets us define a fixed set of named options
from pathlib import Path # pathlib gives us clean, OS-independent file paths


# ---------------------------------------------------------------------------
# Difficulty enum
# ---------------------------------------------------------------------------
# An Enum is like a list of named constants.  Using Difficulty.HARD instead
# of the raw string "hard" means the editor can auto-complete it and the
# interpreter will catch typos at import time — not mid-game.

class Difficulty(Enum):
    EASY   = "easy"
    MEDIUM = "medium"
    HARD   = "hard"


# ---------------------------------------------------------------------------
# Per-difficulty settings
# ---------------------------------------------------------------------------
# A dictionary that maps each Difficulty value to a small dict of settings.
# This pattern is called a "lookup table" — instead of writing a chain of
# if/elif blocks everywhere, we just do DIFFICULTY_SETTINGS[difficulty]["lives"].
#
# min_len / max_len filter the word bank so harder difficulties give longer,
# trickier words.

DIFFICULTY_SETTINGS: dict = {
    Difficulty.EASY:   {"lives": 8, "min_len": 3, "max_len": 6},
    Difficulty.MEDIUM: {"lives": 6, "min_len": 4, "max_len": 9},
    Difficulty.HARD:   {"lives": 4, "min_len": 7, "max_len": 99},
}

# How many hints the player gets per game
MAX_HINTS: int = 2

# Where the persistent stats file lives — same folder as this script.
# Path(__file__) is the path to this config.py file itself.
# .parent goes up one level to the directory that contains it.
STATS_FILE: Path = Path(__file__).parent / "stats.json"

# Where user-created custom word categories are saved.
# This file is gitignored — it's local to each player's machine.
CUSTOM_WORDS_FILE: Path = Path(__file__).parent / "custom_words.json"


# ---------------------------------------------------------------------------
# Animation timing  (seconds)
# ---------------------------------------------------------------------------
# Smaller value = faster animation.  Tweak these to your taste.

TYPING_DELAY:     float = 0.03   # delay between characters in the typewriter effect
STAGE_LINE_DELAY: float = 0.07   # delay between lines when drawing the hangman
WIN_FRAME_DELAY:  float = 0.18   # delay between frames in the win flash animation
LOSS_LINE_DELAY:  float = 0.10   # delay between lines in the loss animation
