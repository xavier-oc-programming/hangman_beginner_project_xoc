"""
words.py — Word bank and word selection for the advanced Hangman game.

Words are grouped into themed categories so the player can choose
what kind of vocabulary they want to be tested on.

Having this in its own module means we could later swap the hard-coded
lists for a file load or an API call without touching any other code —
everything else just calls WordBank.get_word() and doesn't care where
the words come from.
"""

import json    # for reading and writing the custom words save file
import random  # random.choice() picks a random item from a list

from config import CUSTOM_WORDS_FILE


# ---------------------------------------------------------------------------
# Word bank
# ---------------------------------------------------------------------------
# A dictionary where each key is a category name and each value is a list
# of words.  All words are lowercase so we never have to worry about
# case-sensitivity when comparing player guesses.

WORD_BANK: dict[str, list[str]] = {
    "animals": [
        "elephant", "giraffe", "penguin", "crocodile", "butterfly",
        "chimpanzee", "rhinoceros", "flamingo", "porcupine", "platypus",
        "salamander", "chameleon", "wolverine", "armadillo", "orangutan",
        "hedgehog", "mongoose", "albatross", "barracuda", "hamster",
        "jaguar", "leopard", "narwhal", "octopus", "pelican",
        "capybara", "axolotl", "meerkat", "wombat", "tapir",
    ],
    "countries": [
        "brazil", "germany", "indonesia", "argentina", "ethiopia",
        "switzerland", "kazakhstan", "mozambique", "philippines", "venezuela",
        "cambodia", "zimbabwe", "portugal", "malaysia", "colombia",
        "australia", "denmark", "finland", "hungary", "iceland",
        "jamaica", "kuwait", "lebanon", "morocco", "nigeria",
        "uruguay", "slovakia", "tanzania", "ecuador", "myanmar",
    ],
    "technology": [
        "algorithm", "recursion", "database", "encryption", "compiler",
        "bandwidth", "debugging", "firewall", "interface", "iteration",
        "framework", "variable", "function", "refactor", "deployment",
        "abstraction", "inheritance", "polymorphism", "serialization", "middleware",
        "container", "endpoint", "repository", "dependency", "integration",
        "boolean", "iterator", "decorator", "namespace", "exception",
    ],
    "sports": [
        "basketball", "volleyball", "badminton", "gymnastics", "wrestling",
        "decathlon", "bobsled", "lacrosse", "handball", "squash",
        "archery", "fencing", "hurdles", "marathon", "triathlon",
        "snowboard", "waterpolo", "weightlifting", "taekwondo", "cricket",
        "baseball", "football", "hockey", "tennis", "rowing",
        "surfing", "climbing", "biathlon", "skeleton", "curling",
    ],
    "food": [
        "avocado", "broccoli", "cinnamon", "dumpling", "eggplant",
        "focaccia", "guacamole", "hummus", "kimchi", "lasagna",
        "mozzarella", "noodles", "omelette", "paella", "quesadilla",
        "risotto", "saffron", "tiramisu", "vinaigrette", "wonton",
        "pancake", "burrito", "croissant", "falafel", "gazpacho",
        "shakshuka", "bruschetta", "chimichanga", "empanada", "prosciutto",
    ],
}


# ---------------------------------------------------------------------------
# WordBank class
# ---------------------------------------------------------------------------

class WordBank:
    """
    Manages word selection across built-in and user-created categories.

    On startup it loads any custom categories the player has saved previously.
    Built-in and custom words are merged transparently — the rest of the
    game never needs to know which source a word came from.
    """

    def __init__(self) -> None:
        # Load any custom categories saved from previous sessions.
        # _custom maps category name → list of words, same structure as WORD_BANK.
        self._custom: dict[str, list[str]] = self._load_custom()

    # -----------------------------------------------------------------------
    # Private helpers — file I/O for custom words
    # -----------------------------------------------------------------------

    def _load_custom(self) -> dict[str, list[str]]:
        """
        Read custom_words.json from disk.

        Returns an empty dict if the file doesn't exist yet (first run,
        or the player has never added custom words).
        """
        if not CUSTOM_WORDS_FILE.exists():
            return {}
        with open(CUSTOM_WORDS_FILE, "r") as f:
            return json.load(f)

    def _save_custom(self) -> None:
        """Write the current custom word bank to disk."""
        with open(CUSTOM_WORDS_FILE, "w") as f:
            json.dump(self._custom, f, indent=2)

    # -----------------------------------------------------------------------
    # Public interface
    # -----------------------------------------------------------------------

    def list_categories(self) -> list[str]:
        """
        Return all available category names — built-in first, then custom.

        The menu calls this to build its numbered list, so both types
        appear together without the player needing to know the difference.
        """
        built_in = list(WORD_BANK.keys())
        # Add custom categories that don't already exist in WORD_BANK
        custom_only = [c for c in self._custom if c not in built_in]
        return built_in + custom_only

    def list_custom_categories(self) -> list[str]:
        """Return only the user-created category names (used by the word bank screen)."""
        return list(self._custom.keys())

    def word_count(self, category: str) -> int:
        """Total words available in a category across built-in and custom sources."""
        return len(WORD_BANK.get(category, [])) + len(self._custom.get(category, []))

    def get_word(self, category: str, min_len: int, max_len: int) -> str:
        """
        Pick a random word from the given category within the length range.

        Words from WORD_BANK and _custom are combined into one pool so
        difficulty filtering works the same regardless of the source.

        If no words pass the length filter, the full combined list is used
        as a fallback so the game never gets stuck.
        """
        # Combine built-in and custom words for this category
        all_words = WORD_BANK.get(category, []) + self._custom.get(category, [])

        # Filter by the difficulty's word-length range
        pool = [w for w in all_words if min_len <= len(w) <= max_len]

        # Safety fallback — use everything if the filter left nothing
        if not pool:
            pool = all_words

        return random.choice(pool)

    def add_custom_category(self, name: str, words: list[str]) -> None:
        """
        Add words to a custom category and save to disk immediately.

        If the category already exists, new words are appended without
        duplicating any that are already present.
        """
        if name in self._custom:
            # Keep existing words, append only the ones that aren't there yet.
            # set() makes the duplicate check O(1) per word.
            existing = set(self._custom[name])
            new_words = [w for w in words if w not in existing]
            self._custom[name].extend(new_words)
        else:
            self._custom[name] = words

        # Persist immediately so nothing is lost if the program exits
        self._save_custom()
