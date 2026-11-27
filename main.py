"""Locked In: Finals Week. Run with: python main.py"""

from content.story import INTRO, SCENES
from engine.game_engine import run_game
from engine.state import GameState
from security.save_load import load_game
from security.security import ask_int


def main() -> None:
    print(INTRO)
    print("  1. New Game")
    print("  2. Load Game")
    print("  3. Quit")
    pick = ask_int("Enter a number (1-3): ", 1, 3)
    if pick == 3:
        print("  Bye!")
        return

    state = GameState()
    if pick == 2:
        data = load_game()
        if data is not None:
            state = GameState.from_dict(data, SCENES)
            print("  Save loaded. Welcome back.")
    run_game(state)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n  Ctrl+C? Fine. Bye!")
