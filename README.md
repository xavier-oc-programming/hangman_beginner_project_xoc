# Hangman

A command-line Hangman game written in Python — built twice, years apart, to show how much my skills grew.

The **original** was written in September 2024 on Day 7 of learning Python. The **advanced rebuild** came later, rewriting the same game from scratch using everything I'd picked up since: OOP, type hints, dataclasses, ANSI animations, persistent stats, and a clean multi-module architecture.

Both versions are playable through a shared launcher menu.

> Built as Day 7 of [100 Days of Code: The Complete Python Pro Bootcamp](https://www.udemy.com/course/100-days-of-code/)

---

## Getting Started

**Prerequisites:** Python 3.10+ — no external dependencies.

```bash
# Clone the repo
git clone https://github.com/your-username/hangman.git
cd hangman

# Launch the menu
python menu.py
```

Or run either version directly:

```bash
cd original && python main.py
cd advanced && python main.py
```

---

## The Menu

```
 _
| |
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |
                   |___/

  Select a version:

  1  Original   — September 2024 · beginner · plain text
  2  Advanced   — 2025 · OOP · animations · categories · stats
  3  Quit

  Enter 1 / 2 / 3:
```

Quitting from inside either game returns here automatically.

---

## Original Version (`original/`)

Built during the course using only the Python basics covered up to Day 7: loops, functions, conditionals, string manipulation, and imports.

**Demo**

```
 _
| |
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |
                   |___/

Word to guess: _ _ _ _ _ _
****************************6/6 LIVES LEFT****************************
Guess a letter: e
Good guess: e
Word to guess: _ e _ _ _ _

  +---+
  |   |
      |
      |
      |
      |
=========

****************************6/6 LIVES LEFT****************************
Guess a letter:
```

**Features**

- Random word selection from a flat list of 200+ words
- ASCII art hangman that advances with each wrong guess
- Duplicate guess detection
- Input validation (single letters only)
- Answer revealed on defeat

**Structure** — 3 files, procedural

| File | Purpose |
|---|---|
| `main.py` | All game logic and the run loop |
| `hangman_art.py` | ASCII logo, 7 hangman stage drawings, win screen art |
| `hangman_words.py` | Word list |

---

## Advanced Rebuild (`advanced/`)

Came back to the same project after becoming a confident Python developer. Same game, completely rewritten to demonstrate the concepts and patterns I'd learned.

**Features**

- **Difficulty selection** — Easy (8 lives), Medium (6), Hard (4), each filtering word length accordingly
- **Word categories** — Animals, Countries, Technology, Sports, Food (30 words each)
- **Hint system** — 2 hints per game, reveals a random hidden letter
- **ANSI color output** — green for correct guesses, red for wrong, cyan for stats, magenta for hints
- **Animated hangman** — stage drawn line-by-line on each wrong guess
- **Typewriter intro** — logo types itself out on launch
- **Win / loss animations** — flashing win banner, dramatic letter-by-letter word reveal on loss
- **A–Z letter board** — full alphabet displayed each turn, color-coded by guess status
- **Persistent stats** — wins, losses, current streak, best streak saved to `stats.json` between sessions
- **Custom word bank** — add your own categories and words from the menu; saved to `custom_words.json` and available alongside built-in categories immediately
- **Play-again loop** — no need to restart the program between games

**Structure** — 6 modules, OOP

| File | Purpose |
|---|---|
| `main.py` | Entry point, menus, play-again loop |
| `game.py` | `HangmanGame` class — all game logic and the main game loop |
| `display.py` | ANSI colors, animations, letter board, all visual output |
| `words.py` | `WordBank` class — categories, word filtering |
| `stats.py` | `PlayerStats` dataclass — win/loss tracking, JSON save/load |
| `config.py` | Difficulty settings, animation timings, file paths |

---

## Project Structure

```
hangman/
├── menu.py                 # Top-level launcher
├── README.md
├── .gitignore
├── .python-version
├── requirements.txt
├── docs/
│   └── COURSE_NOTES.md     # Original course exercise prompts and lesson breakdown
├── original/               # Day 7 beginner version (September 2024)
│   ├── main.py
│   ├── hangman_art.py
│   └── hangman_words.py
└── advanced/               # Rebuilt version (2025)
    ├── main.py
    ├── game.py
    ├── display.py
    ├── words.py
    ├── stats.py
    └── config.py
```

---

## What I Learned (Original, 2024)

- Splitting a program into functions with single responsibilities
- `random.choice()` for randomized selection
- Generator expressions and `str.join()` to build the display string
- Using a `set` for O(1) duplicate detection on guesses
- Importing names from separate modules

## What I Applied (Advanced Rebuild, 2025)

- OOP — encapsulating all game state in a `HangmanGame` class
- `@dataclass` for clean, boilerplate-free data containers
- `Enum` for strongly-typed difficulty levels and game results
- Full type hints (`str | None`, `list[str]`, `dict[str, list[str]]`)
- Separation of concerns — logic, display, data, and config in isolated modules
- ANSI escape codes for terminal color and animation
- `sys.stdout.write` + `sys.stdout.flush()` for character-by-character output
- `pathlib` + `json` for persistent file I/O
- `subprocess` to launch child processes (used by `menu.py`)
- `str.partition()` for parsing the custom word bank input format (`category* word1, word2, word3`)
- JSON persistence for user-created word categories (`custom_words.json`)

---

## Part of My 100 Days of Code Journey

This is **Day 7** — the first project in my portfolio. The original was written at the very start of my coding journey; the rebuild shows where I am now.

> Original: September 2024 · Rebuild: 2025
