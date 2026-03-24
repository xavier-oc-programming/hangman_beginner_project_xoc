# Day 7 — Course Notes

This document covers the lesson structure, step-by-step exercise prompts, and file context for the Day 7 Hangman project from _100 Days of Code: The Complete Python Pro Bootcamp_.

---

## Lesson Overview

The lesson was structured as a five-step build, adding one feature at a time until the full game was complete. All five steps were solved.

| Step | Focus |
|------|-------|
| 1 | Pick a random word, take one letter guess, check for a match |
| 2 | Build an underscore placeholder and reveal correct letters in position |
| 3 | Add a game loop so guesses continue until the word is fully solved |
| 4 | Add lives, lose condition, and ASCII art hangman stages |
| 5 | Import shared modules, handle repeated guesses, show lives remaining |

---

## Step-by-Step Exercise Prompts

### Step 1 — Basic Guess Check

> Build a [Hangman game](https://en.wikipedia.org/wiki/Hangman_(game)) using everything you have learnt about Python programming.

**TODO-1:** Randomly choose a word from the word_list and assign it to a variable called `chosen_word`. Then print it.

**TODO-2:** Ask the user to guess a letter and assign their answer to a variable called `guess`. Make the string stored in `guess` lowercase.

**TODO-3:** Check if the letter the user guessed (`guess`) is one of the letters in the `chosen_word`. Loop through each of the letters in the `chosen_word` and print "Right" if the letter is a match, "Wrong" if it's not.

---

### Step 2 — Placeholder Display

**TODO-1:**
- Create an empty string called `placeholder`.
- For each letter in the `chosen_word`, add a `_` to `placeholder`.
- So if the `chosen_word` was "apple", `placeholder` should be `_ _ _ _ _` with 5 `_` representing each letter to guess.

**TODO-2:**
- Create an empty string called `display`.
- Loop through each letter in the `chosen_word`.
- If the letter at that position matches `guess`, reveal that letter in `display` at that position.
  - e.g. If the user guessed "p" and the chosen word was "apple", then `display` should be `_ p p _ _`.
- Every letter that is not a match is represented with a `_`.

---

### Step 3 — Game Loop

**TODO-1:**
- Use a `while` loop to let the user guess again.
- The loop should only stop once the user has guessed all the letters in the `chosen_word` — at that point `display` has no more blanks (`_`). Then tell the user they've won.

**TODO-2:**
- Update the `for` loop so that previous guesses are retained in the `display` string.
- At the moment, when the user makes a new guess, the previous guess gets replaced by a `_`. Fix that by storing matched letters.

---

### Step 4 — Lives and ASCII Art

**TODO-1:** Create a variable called `lives` set to `6`.

**TODO-2:**
- If `guess` is not a letter in the `chosen_word`, reduce `lives` by 1.
- If `lives` reaches `0`, end the game and print "You lose."

**TODO-3:** Print the ASCII art from the `stages` list that corresponds to the current number of `lives` remaining.

---

### Step 5 — Final Version (Modules + Polish)

**TODO-1:** Update the word list to use `word_list` from `hangman_words.py`.

**TODO-2:** Update the code to use `stages` from `hangman_art.py`.

**TODO-3:** Import `logo` from `hangman_art.py` and print it at the start of the game.

**TODO-4:** If the user enters a letter they've already guessed, print the letter and let them know — do not deduct a life.
> e.g. _You've already guessed a_

**TODO-5:** If the letter is not in the `chosen_word`, print the letter and let them know it's not in the word.
> e.g. _You guessed d, that's not in the word. You lose a life._

**TODO-6:** Update the lives display to show how many lives remain.
```python
print("****************************<lives>/6 LIVES LEFT****************************")
```

**TODO-7:** On defeat, reveal the correct word.
> e.g. _IT WAS \<correct word\>! YOU LOSE_

---

## File History

The course platform tracked three learner-created drafts before the final version:

| File | Description |
|------|-------------|
| `archive/Xavier_hangman.py` | First personal attempt |
| `archive/Xavier try 2 hangman.py` | Second iteration |
| `archive/Hangman 3 xavier.py` | Third iteration before final clean version |

These are preserved in `original/archive/` as a record of the learning progression.
