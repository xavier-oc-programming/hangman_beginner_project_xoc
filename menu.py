"""
menu.py — Top-level launcher for the Hangman project.

Run this file to choose between the two versions of the game:

    python menu.py

Each game runs as a subprocess — meaning it gets its own isolated Python
process with its own working directory and imports.  When the player quits
a game (or it ends naturally), that process exits and control returns here,
showing the menu again.  The menu's own "Quit" option exits this script.
"""

import subprocess  # lets us launch other Python scripts as child processes
import sys         # sys.executable gives us the path to the current Python binary
from pathlib import Path  # clean, OS-independent file paths

# Path(__file__).parent is the directory containing this script (Day 7/)
BASE = Path(__file__).parent


# ---------------------------------------------------------------------------
# ANSI colors — defined here so we don't need to import from task/ or advanced/
# ---------------------------------------------------------------------------

CYAN    = "\033[96m"
YELLOW  = "\033[93m"
GREEN   = "\033[92m"
RED     = "\033[91m"
DIM     = "\033[2m"
BOLD    = "\033[1m"
RESET   = "\033[0m"


# ---------------------------------------------------------------------------
# Visual helpers
# ---------------------------------------------------------------------------

def clear_screen() -> None:
    """Erase the terminal and move the cursor to the top-left corner."""
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()


BANNER = rf"""{CYAN}{BOLD}
 _
| |
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |
                   |___/
{RESET}"""


def show_menu() -> None:
    """Print the main menu."""
    clear_screen()
    print(BANNER)
    print(f"  {BOLD}Select a version:{RESET}\n")
    print(f"  {GREEN}1{RESET}  Original   "
          f"{DIM}— September 2024 · beginner · plain text{RESET}")
    print(f"  {CYAN}2{RESET}  Advanced   "
          f"{DIM}— 2025 · OOP · animations · categories · stats{RESET}")
    print(f"  {RED}3{RESET}  Quit\n")


# ---------------------------------------------------------------------------
# Game launchers
# ---------------------------------------------------------------------------
# subprocess.run() blocks until the child process exits, then returns here.
# sys.executable ensures we use the same Python interpreter that is running
# this script — important when using virtual environments or pyenv.
# cwd sets the working directory for the child process so its local imports
# (e.g. "from hangman_art import logo") resolve correctly.

def launch_original() -> None:
    """Launch the original beginner Hangman as a subprocess."""
    subprocess.run(
        [sys.executable, "main.py"],
        cwd=str(BASE / "original"),
    )


def launch_advanced() -> None:
    """Launch the advanced Hangman as a subprocess."""
    subprocess.run(
        [sys.executable, "main.py"],
        cwd=str(BASE / "advanced"),
    )


# ---------------------------------------------------------------------------
# Main loop
# ---------------------------------------------------------------------------

def main() -> None:
    """
    Show the menu and respond to the player's choice.

    The while True loop keeps the menu alive until the player picks Quit.
    After a game exits, we loop back and show the menu again automatically.
    """
    while True:
        show_menu()

        choice = input(
            f"{YELLOW}  Enter 1 / 2 / 3: {RESET}"
        ).strip()

        if choice == "1":
            launch_original()
            # Game has exited — loop back to show the menu again

        elif choice == "2":
            launch_advanced()
            # Game has exited — loop back to show the menu again

        elif choice == "3":
            clear_screen()
            print(f"\n  {DIM}Goodbye.{RESET}\n")
            break  # exit the while loop, script ends

        else:
            # Invalid input — brief pause, then redraw the menu
            print(f"{RED}  Please enter 1, 2, or 3.{RESET}")
            import time
            time.sleep(0.8)


# ---------------------------------------------------------------------------
# Entry point guard
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    main()
