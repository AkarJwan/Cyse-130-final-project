"""The four NPCs. Each one is a function that reads and changes the game state."""

from security.security import ask_choice
from systems.challenges import vending_riddle
from systems.inventory import add_item, remove_item

GARY_NEEDS_STAMINA = 4


def talk_to_priya(state) -> None:
    """Priya the sleepy TA: gives you a quarter, and the terminal hint if you wake her up."""
    if state.flag("priya_hint"):
        print("  Priya is grading midterms at 400 words per minute. 'Go, be free.'")
        return
    if state.has("energy drink"):
        print("  Priya cracks one eye open. 'Is that... an energy drink?'")
        if ask_choice("  Give her the energy drink? (y/n): ", {"y", "n"}) == "y":
            remove_item(state, "energy drink")
            state.set_flag("priya_hint")
            print("  She chugs it and sits bolt upright.")
            print("  'The admin terminal? Prof K's password is a Caesar shift of THREE.")
            print("   It's always three. He thinks nobody knows. Everybody knows.'")
            return
        print("  'Rude,' she mumbles, and goes back to sleep.")
        return
    if not state.flag("got_quarter"):
        state.set_flag("got_quarter")
        print("  'mmmph... five more minutes... here, buy me a drink...'")
        print("  She hands you a quarter without opening her eyes.")
        add_item(state, "quarter")
    else:
        print("  'zzz... the curve is... zzz... generous...'")


def talk_to_vendotron(state) -> None:
    """VEND-O-TRON 3000: answer its riddle for a better snack."""
    print("  VEND-O-TRON 3000: 'GREETINGS, SLEEP-DEPRIVED CUSTOMER.'")
    if not state.has("quarter"):
        print("  'NO COIN, NO SERVICE, MEATBAG.'")
        return
    remove_item(state, "quarter")
    print("  You feed it the quarter. It whirs suspiciously.")
    if vending_riddle(state):
        print("  'CORRECT. YOU MAY HAVE THE PREMIUM COMBO.'")
        add_item(state, "granola bar")
        add_item(state, "energy drink")
    else:
        print("  'WRONG. I AM KEEPING YOUR DIGNITY. HERE IS A PITY SNACK.'")
        print("  A granola bar falls out and bonks you on the head. (-1 stamina)")
        add_item(state, "granola bar")
        state.change_stamina(-1)


def talk_to_pickles(state) -> None:
    """Pickles the raccoon: trade him a snack for the keycard he stole."""
    if state.flag("pickles_traded"):
        print("  Pickles is napping in the bin, full and happy.")
        return
    if not state.has("granola bar"):
        print("  A raccoon pops out of the bin. Its name tag says PICKLES.")
        print("  He's holding a keycard in his tiny hands, staring at the vending machine.")
        print("  He clearly wants a snack.")
        return
    print("  Pickles sniffs the air. His eyes lock onto your granola bar.")
    print("  He holds up the keycard. A trade is being offered.")
    if ask_choice("  Trade the granola bar for the keycard? (y/n): ", {"y", "n"}) == "y":
        remove_item(state, "granola bar")
        add_item(state, "keycard")
        state.set_flag("pickles_traded")
        print("  Pickles drops the keycard and vanishes into the bin. Pleasure doing business.")
    else:
        remove_item(state, "granola bar")
        print("  Pickles steals the granola bar anyway and runs off with both.")
        print("  You have been robbed by a raccoon. (canon event)")


def talk_to_gary(state) -> None:
    """Gary the night janitor: help with the buffer and he opens the loading dock."""
    print("  Gary: 'Oh hey kid. Locked in too, huh? Security update ate my badge.'")
    if not state.flag("met_gary"):
        state.set_flag("met_gary")
        print("  'That raccoon Pickles stole my spare keycard on Tuesday. Little thief.'")
    print("  'Help me push this buffer up the ramp and I'll cut the dock chain.'")
    if ask_choice("  Help Gary? (y/n): ", {"y", "n"}) == "n":
        print("  Gary: 'Suit yourself. I'll be here. Forever, apparently.'")
        return
    if state.stamina < GARY_NEEDS_STAMINA:
        print("  You push. The buffer does not move. You nearly pass out. (-1 stamina)")
        print(f"  Gary: 'You look like a zombie. Get some energy first.' (need {GARY_NEEDS_STAMINA} stamina)")
        state.change_stamina(-1)
        return
    state.change_stamina(-2)
    state.scene = "end_gary"
