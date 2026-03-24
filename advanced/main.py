"""
main.py — Entry point and menu system for the advanced Hangman game.

This file ties all the other modules together:
  1. Shows the animated intro and loads saved stats.
  2. Presents the difficulty and category menus.
  3. Creates a HangmanGame instance and runs it.
  4. Saves the result and offers a rematch.

Think of this as the "conductor" — it doesn't contain game rules or
display logic itself, it just calls the right functions at the right time.
"""

from config import Difficulty, DIFFICULTY_SETTINGS  # difficulty enum + settings table
from words  import WordBank                          # word selection
from stats  import load_stats, save_stats            # persistent stats I/O
from game   import HangmanGame, GameResult           # the game class and result enum
import display                                       # all visual output


# ---------------------------------------------------------------------------
# Menu helpers
# ---------------------------------------------------------------------------

# Sentinel string returned by choose_difficulty() when the player picks
# the Word Bank option — checked in main() to open the right screen.
_WORD_BANK = "word_bank"


def choose_difficulty() -> Difficulty | str | None:
    """
    Show the difficulty menu and return:
      - A Difficulty enum  for options 1 / 2 / 3
      - The string _WORD_BANK  for option 4 (open word bank manager)
      - None               for option 5 (quit to main menu)
    """
    options: dict[str, Difficulty] = {
        "1": Difficulty.EASY,
        "2": Difficulty.MEDIUM,
        "3": Difficulty.HARD,
    }

    while True:
        print(f"\n{display.BOLD}  Choose a difficulty:{display.RESET}")
        print(f"  {display.GREEN}1{display.RESET} — Easy      "
              f"({DIFFICULTY_SETTINGS[Difficulty.EASY]['lives']} lives, shorter words)")
        print(f"  {display.YELLOW}2{display.RESET} — Medium    "
              f"({DIFFICULTY_SETTINGS[Difficulty.MEDIUM]['lives']} lives, medium words)")
        print(f"  {display.RED}3{display.RESET} — Hard      "
              f"({DIFFICULTY_SETTINGS[Difficulty.HARD]['lives']} lives, longer words)")
        print(f"  {display.CYAN}4{display.RESET} — Word Bank  "
              f"{display.DIM}(add your own categories){display.RESET}")
        print(f"  {display.DIM}5 — Quit{display.RESET}\n")

        choice = input(
            f"{display.YELLOW}  Enter 1 / 2 / 3 / 4 / 5: {display.RESET}"
        ).strip()

        if choice == "4":
            return _WORD_BANK
        if choice == "5":
            return None
        if choice in options:
            return options[choice]

        print(f"{display.RED}  Please enter 1, 2, 3, 4, or 5.{display.RESET}")


def parse_word_bank_input(raw: str) -> tuple[str, list[str]] | None:
    """
    Parse a word bank entry in the format:  category* word1, word2, word3

    Returns a (category_name, words_list) tuple on success, or None if the
    input doesn't match the expected format.

    str.partition('*') splits on the first * only, so a category name can't
    accidentally contain a *.  Each word is stripped of whitespace and must
    be purely alphabetic (numbers and symbols are rejected).
    """
    if "*" not in raw:
        return None

    # partition returns (before, separator, after) — cleaner than split('*', 1)
    category, _, words_str = raw.partition("*")
    category = category.strip().lower()

    # Split on commas, strip each word, discard blanks and non-alpha entries
    words = [w.strip().lower() for w in words_str.split(",") if w.strip().isalpha()]

    if not category or not words:
        return None

    return category, words


def manage_word_bank(word_bank: WordBank) -> None:
    """
    Interactive screen for viewing and adding custom word categories.

    The player types entries in the format  category* word1, word2, word3
    and presses Enter to save.  Pressing Enter on a blank line exits back
    to the difficulty menu.

    Custom categories are saved to custom_words.json immediately so they
    persist across sessions and are available in the category menu.
    """
    while True:
        display.clear_screen()
        display.show_logo_static()

        print(f"\n{display.BOLD}  WORD BANK{display.RESET}\n")

        # Show any categories the player has already created
        custom = word_bank.list_custom_categories()
        if custom:
            print(f"  {display.CYAN}Your custom categories:{display.RESET}")
            for name in custom:
                count = word_bank.word_count(name)
                print(
                    f"    {display.CYAN}·{display.RESET} "
                    f"{name.capitalize()}  "
                    f"{display.DIM}({count} words){display.RESET}"
                )
            print()
        else:
            print(f"  {display.DIM}No custom categories yet.{display.RESET}\n")

        # Usage instructions
        print(f"  {display.DIM}Format : category* word1, word2, word3{display.RESET}")
        print(f"  {display.DIM}Example: colors* blue, green, yellow{display.RESET}\n")

        raw = input(
            f"{display.YELLOW}  Add a category (or press Enter to go back): {display.RESET}"
        ).strip()

        # Blank input → return to difficulty menu
        if not raw:
            break

        result = parse_word_bank_input(raw)

        if result is None:
            print(
                f"\n{display.RED}  Invalid format — "
                f"use: category* word1, word2, word3{display.RESET}"
            )
            display.pause(2.0)
            continue

        name, words = result
        word_bank.add_custom_category(name, words)
        print(
            f"\n{display.GREEN}  '{name.capitalize()}' saved "
            f"with {len(words)} word(s).{display.RESET}"
        )
        display.pause(1.5)


def choose_category(word_bank: WordBank) -> str:
    """
    Show the category menu and return the player's choice as a string.

    We receive the WordBank object so we can ask it for the list of
    available categories — this keeps the category names in one place (words.py).
    """
    categories = word_bank.list_categories()  # e.g. ["animals", "countries", ...]

    while True:
        print(f"\n{display.BOLD}  Choose a category:{display.RESET}")

        # enumerate(list, start=1) gives us pairs of (1, "animals"), (2, "countries") etc.
        # We use this to print a numbered menu without managing the index manually.
        for i, name in enumerate(categories, start=1):
            print(f"  {display.CYAN}{i}{display.RESET} — {name.capitalize()}")

        choice = input(
            f"\n{display.YELLOW}  Enter a number: {display.RESET}"
        ).strip()

        # isdigit() returns True only for strings like "1", "2" — not "1.5" or "-1"
        if choice.isdigit() and 1 <= int(choice) <= len(categories):
            # Subtract 1 to convert from 1-based menu to 0-based list index
            return categories[int(choice) - 1]

        print(f"{display.RED}  Invalid choice. Please try again.{display.RESET}")


# ---------------------------------------------------------------------------
# Main program loop
# ---------------------------------------------------------------------------

def main() -> None:
    """
    The outer game loop — runs until the player decides to quit.

    Each iteration of the while True loop is one complete game.
    After each game the player is asked "play again?" — if they say
    no, we break out of the loop and the program ends.
    """
    # Create the word bank once; it's reused across all rounds in a session
    word_bank = WordBank()

    # Load stats from disk (or start fresh if no save file exists yet)
    stats = load_stats()

    # ---- Animated intro + stats overview ----
    display.clear_screen()
    display.show_logo_animated()
    display.show_stats(stats)

    # ---- Main play-again loop ----
    # quit_from_menu is True when the player exits via option 4 on the difficulty
    # screen — in that case we skip the goodbye screen and return silently.
    quit_from_menu = False

    while True:
        display.clear_screen()
        display.show_logo_static()   # static — animation already played on intro

        # --- Menu: pick difficulty and category ---
        difficulty = choose_difficulty()

        # Option 5 — quit back to the top-level menu silently
        if difficulty is None:
            quit_from_menu = True
            break

        # Option 4 — open the word bank manager, then loop back to the menu
        if difficulty == _WORD_BANK:
            manage_word_bank(word_bank)
            continue

        category = choose_category(word_bank)

        # --- Pick a word that matches the chosen settings ---
        settings = DIFFICULTY_SETTINGS[difficulty]  # dict with lives/min_len/max_len
        word = word_bank.get_word(
            category = category,
            min_len  = settings["min_len"],
            max_len  = settings["max_len"],
        )

        # --- Create a fresh game instance and run it ---
        # A new HangmanGame object resets all state for this round
        game   = HangmanGame(word=word, difficulty=difficulty)
        result = game.play()   # blocks until the game ends, returns a GameResult

        # --- Handle the result ---
        if result == GameResult.WIN:
            stats.record_win()
            save_stats(stats)        # persist the updated stats to disk immediately

        elif result == GameResult.LOSS:
            stats.record_loss()
            save_stats(stats)

        elif result == GameResult.QUIT:
            # Player bailed mid-game — don't record it as a win or loss
            print(f"\n{display.YELLOW}  Game exited early.{display.RESET}\n")

        # Show the updated stats after every finished or abandoned game.
        # Stats stay on screen until the player responds to the prompt below.
        display.show_stats(stats)

        # --- Play again? ---
        again = input(
            f"{display.YELLOW}  Play again? (y/n): {display.RESET}"
        ).strip().lower()

        if again != "y":
            # Any input other than "y" ends the session
            break

    # ---- Goodbye screen — skipped when the player quit via option 4 ----
    if not quit_from_menu:
        display.clear_screen()
        print(f"\n{display.CYAN}{display.BOLD}  Thanks for playing!{display.RESET}")
        display.show_stats(stats)
        display.pause(8.0)
        print(f"  {display.DIM}See you next time!\n{display.RESET}")


# ---------------------------------------------------------------------------
# Entry point guard
# ---------------------------------------------------------------------------
# Python sets the special variable __name__ to "__main__" when you run a
# file directly (python main.py), but to the module's name when another
# file imports it.  This check means main() only runs when we intend it to —
# if someone imports this module for testing, main() won't execute.

if __name__ == "__main__":
    main()
