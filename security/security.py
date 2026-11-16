"""Cyber Pack 1: every bit of player input goes through these two helpers."""


def _read(prompt: str) -> str:
    # input() blows up on Ctrl+D / Ctrl+Z or a closed pipe, so quit cleanly instead
    try:
        return input(prompt)
    except EOFError:
        print("\n  No more input. Bye!")
        raise SystemExit(0)


def ask_choice(prompt: str, valid: set[str]) -> str:
    """Keep asking until the user types one of the valid choices."""
    while True:
        answer = _read(prompt).strip().lower()
        if answer in valid:
            return answer
        print(f"  Invalid choice. Try one of: {', '.join(sorted(valid))}")


def ask_int(prompt: str, lo: int, hi: int) -> int:
    """Keep asking until the user types an integer in [lo, hi]."""
    while True:
        try:
            value = int(_read(prompt))
            if lo <= value <= hi:
                return value
            print(f"  Number must be between {lo} and {hi}.")
        except ValueError:
            print("  Please type a whole number.")
