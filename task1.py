import random

# ── List of predefined words ──────────────────────────────────────────────────
WORDS = ["python", "hangman", "keyboard", "science", "library"]

# ── Hangman drawing stages (0 wrong → 6 wrong) ───────────────────────────────
STAGES = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========
    """,
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
    """,
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
    """,
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
    """,
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
    """,
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
    """,
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
    """
]

MAX_WRONG = 6


def display_word(word, guessed):
    """Show guessed letters and blanks for the rest."""
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play():
    # random.choice() picks one item from the list at random
    word = random.choice(WORDS)

    guessed = []      # list  – tracks all letters the player has tried
    wrong   = 0       # int   – counts incorrect guesses

    print("\n🎮  Welcome to Hangman!")
    print(f"    The word has {len(word)} letters. You have {MAX_WRONG} wrong guesses.\n")

    # ── while loop: keep playing until won or out of guesses ─────────────────
    while wrong < MAX_WRONG and not all(letter in guessed for letter in word):

        print(STAGES[wrong])
        print("Word:    ", display_word(word, guessed))

        wrong_letters = [l for l in guessed if l not in word]
        print("Wrong:   ", " ".join(wrong_letters) if wrong_letters else "-")
        print(f"Chances left: {MAX_WRONG - wrong}\n")

        # ── Get a valid single letter from the player ─────────────────────────
        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("⚠️  Please enter a single letter.\n")
            continue

        if guess in guessed:
            print(f"  You already guessed '{guess}'. Try another.\n")
            continue

        guessed.append(guess)   # list.append() adds the letter

        # ── if / else: correct or wrong guess ────────────────────────────────
        if guess in word:
            print(f"  ✅  '{guess}' is in the word!\n")
        else:
            wrong += 1
            print(f"  ❌  '{guess}' is NOT in the word. ({wrong}/{MAX_WRONG})\n")

    # ── Final result ──────────────────────────────────────────────────────────
    print(STAGES[wrong])

    if all(letter in guessed for letter in word):
        print(f"🎉  You won! The word was '{word.upper()}'.")
    else:
        print(f"💀  Game over! The word was '{word.upper()}'.")


# ── Main loop: ask to play again ──────────────────────────────────────────────
while True:
    play()
    again = input("\nPlay again? (yes / no): ").strip().lower()
    if again not in ("yes", "y"):
        print("Thanks for playing! Bye 👋")
        break