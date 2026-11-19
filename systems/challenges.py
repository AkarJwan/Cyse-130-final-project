"""The two challenges. Each returns True on success, False on failure."""

from security.security import ask_choice, ask_int

PASSWORD = "COFFEE"
SHIFT = 3
MAX_TRIES = 3


def caesar_shift(text: str, shift: int) -> str:
    """Shift every letter forward by `shift` (use a negative number to decode)."""
    out = ""
    for ch in text:
        if ch.isalpha():
            out += chr((ord(ch.upper()) - ord("A") + shift) % 26 + ord("A"))
        else:
            out += ch
    return out


def terminal_hack(state) -> bool:
    """Challenge 1: decode the Caesar-shifted admin password in 3 tries."""
    if state.flag("terminal_locked"):
        print("  TERMINAL LOCKED. TOO MANY FAILED ATTEMPTS. (it's over, buddy)")
        return False

    scrambled = caesar_shift(PASSWORD, SHIFT)
    print("\n  The password hint field shows: " + scrambled)
    print("  Underneath someone scribbled: 'decode it, then you're in'.")

    hi = 25
    if state.has("sticky note"):
        hi = 5
        print("  Your sticky note says the shift is less than 6.")
    if state.flag("priya_hint"):
        print("  Priya said Prof K always uses three. Always.")

    for attempt in range(1, MAX_TRIES + 1):
        print(f"\n  Attempt {attempt} of {MAX_TRIES}. (0 = walk away)")
        shift = ask_int(f"  Shift the letters back by how many (0-{hi}): ", 0, hi)
        if shift == 0:
            print("  You back away from the terminal slowly.")
            return False
        guess = caesar_shift(scrambled, -shift)
        print(f"  Decoded: {guess}")
        if guess == PASSWORD:
            print("  >>> ACCESS GRANTED <<<")
            return True
        print("  >>> ACCESS DENIED <<<")

    state.set_flag("terminal_locked")
    state.minutes_left = max(0, state.minutes_left - 5)
    print("\n  INTRUSION DETECTED. Terminal locked. Police ETA moved up 5 minutes!")
    return False


def vending_riddle(state) -> bool:
    """Challenge 2: answer VEND-O-TRON's riddle."""
    print("\n  VEND-O-TRON 3000: 'ANSWER MY RIDDLE, FLESH UNIT.'")
    print("  'I have keys but open no locks. I have space but no room.")
    print("   You can enter, but you can't go outside. What am I?'")
    print("    a) a piano")
    print("    b) a keyboard")
    print("    c) a hotel")
    answer = ask_choice("  Your answer (a/b/c): ", {"a", "b", "c"})
    return answer == "b"
