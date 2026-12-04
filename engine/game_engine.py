"""Main game loop and routing between scenes."""

from content.npcs import talk_to_gary, talk_to_pickles, talk_to_priya, talk_to_vendotron
from content.story import ENDINGS, MAP_ART, SCENES
from security.save_load import save_game
from security.security import ask_choice, ask_int
from systems.challenges import terminal_hack
from systems.inventory import add_item, show_inventory, use_item

GLOBAL_OPTIONS = ["View Map", "Check Inventory", "Use Item", "Save Game", "Quit"]
MOVES_PER_YAWN = 6  # every N actions you lose 1 stamina from being sleepy


def show_map(state) -> None:
    print(MAP_ART)
    print(f"  You are in: {SCENES[state.scene]['name']}")


def show_ending(state) -> None:
    title, text = ENDINGS[state.scene]
    print("\n" + "=" * 62)
    print(f"  {title}")
    print("=" * 62)
    print(text)
    if state.scene == "end_caught":
        return
    print(f"\n  Finished in {state.moves} moves with {state.minutes_left} minutes to spare.")


def route(state, action: str) -> None:
    """if/elif on the current scene + the action the player picked."""
    scene = state.scene

    if action.startswith("go_"):
        state.scene = action[3:]
    elif scene == "lab" and action == "search_bench":
        if state.flag("searched_bench"):
            print("  Just crumbs and a broken calculator now.")
        else:
            state.set_flag("searched_bench")
            print("  Under a pile of energy drink cans you find a sticky note.")
            add_item(state, "sticky note")
    elif scene == "lab" and action == "talk_priya":
        talk_to_priya(state)
    elif scene == "hallway" and action == "front_door":
        if state.has("keycard"):
            print("  You swipe the keycard...")
            state.scene = "end_escape"
        else:
            print("  The reader blinks red: 'VALID KEYCARD REQUIRED.' Rude.")
    elif scene == "vending" and action == "talk_vend":
        talk_to_vendotron(state)
    elif scene == "vending" and action == "talk_pickles":
        talk_to_pickles(state)
    elif scene == "server" and action == "terminal":
        if terminal_hack(state):
            state.scene = "end_hacker"
    elif scene == "dock" and action == "talk_gary":
        talk_to_gary(state)
    else:
        print("  Nothing happens. Weird.")


def pass_time(state) -> None:
    """Each room action costs a minute, and you get sleepier as you go."""
    state.moves += 1
    state.minutes_left = max(0, state.minutes_left - 1)
    if state.moves % MOVES_PER_YAWN == 0:
        state.change_stamina(-1)
        print(f"  *yaaawn* You're getting sleepy. (-1 stamina, now {state.stamina})")
    if state.minutes_left in (10, 5):
        print(f"  !!! ALARM: police arrive in {state.minutes_left} minutes !!!")


def run_game(state) -> None:
    """The main loop. Runs until an ending or the player quits."""
    while True:
        if state.scene not in ENDINGS and (state.stamina <= 0 or state.minutes_left <= 0):
            if state.stamina <= 0:
                print("\n  Your eyes close. You slide gently onto the floor...")
            state.scene = "end_caught"
        if state.scene in ENDINGS:
            show_ending(state)
            return

        scene = SCENES[state.scene]
        print("\n" + "-" * 62)
        print(f"  {scene['name'].upper()}   |  Stamina: {state.stamina}  |  Police in: {state.minutes_left} min")
        print("-" * 62)
        print(scene["text"])

        options = [label for _, label in scene["choices"]] + GLOBAL_OPTIONS
        print("\nWhat would you like to do?")
        for i, label in enumerate(options, start=1):
            print(f"  {i}. {label}")
        pick = ask_int(f"Enter a number (1-{len(options)}): ", 1, len(options))

        n_scene = len(scene["choices"])
        if pick <= n_scene:
            route(state, scene["choices"][pick - 1][0])
            if state.scene not in ENDINGS:
                pass_time(state)
            continue

        option = options[pick - 1]
        if option == "View Map":
            show_map(state)
        elif option == "Check Inventory":
            show_inventory(state)
        elif option == "Use Item":
            use_item(state)
        elif option == "Save Game":
            if save_game(state.to_dict()):
                print("  Game saved to savegame.json.")
        elif option == "Quit":
            if ask_choice("  Quit without saving? (y/n): ", {"y", "n"}) == "y":
                print("  Bye! Good luck on finals.")
                return
