"""
stats.py — Persistent player statistics for the advanced Hangman game.

Stats survive between sessions because we save them to a JSON file on disk.
We use a dataclass to hold the numbers cleanly without writing a lot of
boilerplate __init__ code.
"""

import json                              # built-in module for reading/writing JSON
from dataclasses import dataclass, asdict  # dataclass auto-generates __init__ etc.
from pathlib import Path                 # safe, cross-platform file paths

from config import STATS_FILE            # the Path to our save file


# ---------------------------------------------------------------------------
# PlayerStats dataclass
# ---------------------------------------------------------------------------
# The @dataclass decorator automatically writes __init__, __repr__, and
# __eq__ for us based on the field declarations below.
# Instead of writing  self.wins = wins  inside an __init__, we just declare
# the fields with their default values and Python handles the rest.

@dataclass
class PlayerStats:
    wins:           int = 0  # total games won
    losses:         int = 0  # total games lost
    current_streak: int = 0  # consecutive wins in a row right now
    best_streak:    int = 0  # highest streak ever reached

    # -----------------------------------------------------------------------
    # Properties — computed values derived from the stored fields.
    #
    # @property makes a method callable like an attribute:
    #   stats.total_games   (no parentheses needed)
    # instead of:
    #   stats.total_games()
    # It reads more naturally and prevents callers from changing the value.
    # -----------------------------------------------------------------------

    @property
    def total_games(self) -> int:
        """Total games played (wins + losses)."""
        return self.wins + self.losses

    @property
    def win_rate(self) -> float:
        """Win percentage between 0 and 100.  Returns 0.0 before any games."""
        if self.total_games == 0:
            return 0.0
        # Cast to float so we get a decimal, not integer division
        return (self.wins / self.total_games) * 100

    # -----------------------------------------------------------------------
    # Mutation methods — update stats after each completed game
    # -----------------------------------------------------------------------

    def record_win(self) -> None:
        """Call this when the player successfully guesses the word."""
        self.wins += 1
        self.current_streak += 1
        # max() returns whichever value is larger — keeps best_streak updated
        self.best_streak = max(self.best_streak, self.current_streak)

    def record_loss(self) -> None:
        """Call this when the player runs out of lives."""
        self.losses += 1
        self.current_streak = 0  # losing resets the winning streak


# ---------------------------------------------------------------------------
# Load / save helpers
# ---------------------------------------------------------------------------
# These are plain functions (not methods) because they deal with the file
# system, not the stats data itself.  Keeping I/O separate from data
# makes both easier to test and change independently.

def load_stats() -> PlayerStats:
    """
    Read saved stats from the JSON file and return a PlayerStats object.

    If the file doesn't exist yet (first ever run), we return a fresh
    PlayerStats with all zeros — no error, no crash.
    """
    if not STATS_FILE.exists():
        return PlayerStats()  # brand-new player, start from zero

    # 'with open(...) as f' is a context manager.
    # It guarantees the file is closed properly even if an error occurs.
    with open(STATS_FILE, "r") as f:
        data = json.load(f)  # parse the JSON text into a Python dictionary

    # ** unpacks the dict as keyword arguments:
    # PlayerStats(wins=3, losses=1, current_streak=2, best_streak=4)
    return PlayerStats(**data)


def save_stats(stats: PlayerStats) -> None:
    """
    Write the current stats to the JSON file on disk.

    asdict() converts our dataclass into a plain dict that json.dump
    can serialize.  indent=2 makes the file human-readable — useful
    if you ever want to inspect or manually edit the save file.
    """
    with open(STATS_FILE, "w") as f:
        json.dump(asdict(stats), f, indent=2)
