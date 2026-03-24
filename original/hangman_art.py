# hangman_art.py — ASCII art assets for the Day 7 Hangman game
#
# This file is imported by main.py:
#   from hangman_art import logo, stages
#
# Keeping art in its own file means main.py stays clean and focused
# on game logic — it doesn't need to see these big strings.


# ---------------------------------------------------------------------------
# stages — the hangman drawings
# ---------------------------------------------------------------------------
# 'stages' is a list of 7 strings.  Each string is one ASCII drawing.
# The index we use to look up a stage equals the number of lives remaining:
#
#   stages[6]  →  empty gallows (full lives, no wrong guesses yet)
#   stages[5]  →  head only
#   stages[4]  →  head + body
#   stages[3]  →  head + body + one arm
#   stages[2]  →  head + body + both arms
#   stages[1]  →  head + body + both arms + one leg
#   stages[0]  →  full hangman (no lives left — game over)
#
# r"..." is a "raw string".  The r prefix tells Python to treat every
# backslash as a literal character, not the start of an escape sequence
# (e.g. \n means newline in a regular string, but literally \n in a raw string).
# This is important here because the art uses \ characters for the arms and legs.

stages = [
    # stages[0] — 0 lives left — full hangman
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
""",
    # stages[1] — 1 life left — missing one leg
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
    # stages[2] — 2 lives left — missing both legs
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
    # stages[3] — 3 lives left — one arm
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    # stages[4] — 4 lives left — body only
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    # stages[5] — 5 lives left — head only
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    # stages[6] — 6 lives left — empty gallows (start of game)
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
]


# ---------------------------------------------------------------------------
# logo — the game title in ASCII art
# ---------------------------------------------------------------------------
# Displayed once at the start of the game.
# Also a raw string (r"...") for the same backslash reason as above.

logo = r"""
 _
| |
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |
                   |___/
"""


# ---------------------------------------------------------------------------
# win_art — displayed on the win end screen
# ---------------------------------------------------------------------------
# Originally written in archive/Xavier_hangman.py during the course.
# Moved here so all art lives in one place and main.py stays clean.

win_art = r"""
**************************CONGRATULATIONS!!! YOU WIN!!! ***********************

$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$'               `$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
$$$$$$$$$$$$$$$$$$$$$$$$$$$$'                   `$$$$$$$$$$$$$$$$$$$$$$$$$$$$
$$$'`$$$$$$$$$$$$$'`$$$$$$!                       !$$$$$$'`$$$$$$$$$$$$$'`$$$
$$$$  $$$$$$$$$$$  $$$$$$$                         $$$$$$$  $$$$$$$$$$$  $$$$
$$$$. `$' \' \$`  $$$$$$$!                         !$$$$$$$  '$/ `/ `$' .$$$$
$$$$$. !\  i  i .$$$$$$$$                           $$$$$$$$. i  i  /! .$$$$$
$$$$$$   `--`--.$$$$$$$$$                           $$$$$$$$$.--'--'   $$$$$$
$$$$$$L        `$$$$$^^$$                           $$^^$$$$$'        J$$$$$$
$$$$$$$.   .'   ""~   $$$    $.                 .$  $$$   ~""   `.   .$$$$$$$
$$$$$$$$.  ;      .e$$$$$!    $$.             .$$  !$$$$$e,      ;  .$$$$$$$$
$$$$$$$$$   `.$$$$$$$$$$$$     $$$.         .$$$   $$$$$$$$$$$$.'   $$$$$$$$$
$$$$$$$$    .$$$$$$$$$$$$$!     $$`$$$$$$$$'$$    !$$$$$$$$$$$$$.    $$$$$$$$
$JT&yd$     $$$$$$$$$$$$$$$$.    $    $$    $   .$$$$$$$$$$$$$$$$     $by&TL$
                                 $    $$    $
                                 $.   $$   .$
                                 `$        $'
                                  `$$$$$$$$'
"""
