"""Inventory: add, remove, show and use items."""

from security.security import ask_int

ITEMS = {
    "quarter": "A shiny quarter. VEND-O-TRON 3000 might want it.",
    "granola bar": "Crunchy. Eat it for +1 stamina, or maybe someone else is hungry.",
    "energy drink": "Radioactive green. +3 stamina, or a gift for a tired TA.",
    "sticky note": "Prof K's handwriting: 'admin pw = caesar shift, less than 6'",
    "keycard": "Gary's old spare keycard, a little chewed on.",
}


def add_item(state, item: str) -> None:
    if not state.has(item):
        state.inventory.append(item)
        print(f"  [+] You got: {item}")


def remove_item(state, item: str) -> None:
    if state.has(item):
        state.inventory.remove(item)


def show_inventory(state) -> None:
    print("\n  --- Inventory ---")
    if not state.inventory:
        print("  (empty pockets, just lint)")
    for item in state.inventory:
        print(f"  - {item}: {ITEMS.get(item, '???')}")


def use_item(state) -> None:
    """Let the player pick an item and apply its effect for the current scene."""
    if not state.inventory:
        print("  You have nothing to use.")
        return
    show_inventory(state)
    for i, item in enumerate(state.inventory, start=1):
        print(f"  {i}. {item}")
    print(f"  {len(state.inventory) + 1}. Never mind")
    pick = ask_int(f"Use which item (1-{len(state.inventory) + 1}): ", 1, len(state.inventory) + 1)
    if pick == len(state.inventory) + 1:
        return
    item = state.inventory[pick - 1]

    if item == "energy drink":
        remove_item(state, item)
        state.change_stamina(3)
        print(f"  You chug it. Your eyes vibrate. Stamina is now {state.stamina}.")
    elif item == "granola bar":
        remove_item(state, item)
        state.change_stamina(1)
        print(f"  Crunch crunch. Stamina is now {state.stamina}.")
    elif item == "keycard":
        if state.scene == "hallway":
            state.scene = "end_escape"
        else:
            print("  Nothing to swipe here. The front doors are off the hallway.")
    elif item == "sticky note":
        print(f"  It says: {ITEMS['sticky note']}")
    elif item == "quarter":
        print("  You flip the quarter. Heads. VEND-O-TRON 3000 is probably the move.")
