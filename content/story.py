"""All the story text. Scenes are dicts so the engine never has to hardcode words."""

INTRO = """
==============================================================
                 LOCKED IN: FINALS WEEK
==============================================================
You fell asleep studying in the engineering basement. Again.
While you were out, a buggy security update locked every door
in the building and pinged campus police.

Get out before they arrive, or explain to the dean why you were
drooling on a lab keyboard at 2 AM.

How to play:
  - Pick an option by typing its number and pressing Enter.
  - Every action in a room costs 1 minute. Checking the map,
    your inventory, using items and saving are free.
  - If your stamina hits 0 you pass out. If the timer hits 0,
    the cops find you. Both are bad.
==============================================================
"""

# each choice is (action_id, label). the engine routes on scene + action_id
SCENES = {
    "lab": {
        "name": "Basement Lab B-12",
        "text": (
            "You peel your face off a keyboard. The clock says 2:07 AM.\n"
            "Red lights spin. A robot voice loops: 'LOCKDOWN ENGAGED. CAMPUS\n"
            "POLICE NOTIFIED.' In the corner, Priya the TA is asleep on a\n"
            "beanbag, hugging a stack of ungraded midterms."
        ),
        "choices": [
            ("go_hallway", "Stumble out to the hallway"),
            ("search_bench", "Search the lab bench"),
            ("talk_priya", "Poke Priya, the sleeping TA"),
        ],
    },
    "hallway": {
        "name": "Main Hallway",
        "text": (
            "A long hallway that smells like floor wax and despair. The front\n"
            "doors are at the far end, with a card reader blinking red."
        ),
        "choices": [
            ("go_lab", "Go back to the lab"),
            ("go_vending", "Go to the vending alcove"),
            ("go_server", "Go to the server room"),
            ("go_dock", "Go to the loading dock"),
            ("front_door", "Try the front doors"),
        ],
    },
    "vending": {
        "name": "Vending Alcove",
        "text": (
            "VEND-O-TRON 3000 hums with an attitude. Something in the\n"
            "recycling bin is rustling. Two little eyes stare at you."
        ),
        "choices": [
            ("go_hallway", "Back to the hallway"),
            ("talk_vend", "Talk to VEND-O-TRON 3000"),
            ("talk_pickles", "Approach the recycling bin"),
        ],
    },
    "server": {
        "name": "Server Room",
        "text": (
            "It's freezing and loud. One admin terminal glows in the dark:\n"
            "'BUILDING CONTROL - ENTER ADMIN PASSWORD'."
        ),
        "choices": [
            ("go_hallway", "Back to the hallway"),
            ("terminal", "Sit down at the admin terminal"),
        ],
    },
    "dock": {
        "name": "Loading Dock",
        "text": (
            "A big roll-up door, chained shut. Gary the night janitor is\n"
            "leaning on a floor buffer the size of a small car."
        ),
        "choices": [
            ("go_hallway", "Back to the hallway"),
            ("talk_gary", "Talk to Gary"),
        ],
    },
}

ENDINGS = {
    "end_escape": (
        "ENDING 1: CLEAN ESCAPE",
        "You swipe Gary's old keycard. The reader goes green, the doors\n"
        "slide open, and the cold air hits you like a fresh start. You walk\n"
        "home, sleep four hours, and somehow pass the final.",
    ),
    "end_hacker": (
        "ENDING 2: UNLOCK EVERYTHING",
        "ACCESS GRANTED. You cancel the lockdown, open every door in the\n"
        "building, and leave a polite note to IT about changing the admin\n"
        "password. The next morning IT offers you a part-time job.",
    ),
    "end_gary": (
        "ENDING 3: BREAKFAST WITH GARY",
        "You and Gary shove the buffer up the ramp. He unchains the dock\n"
        "door, and his shift is over too, so you get pancakes at the diner.\n"
        "Gary tells you about the 1998 vending machine incident. Legendary.",
    ),
    "end_caught": (
        "ENDING 4: CAUGHT",
        "Flashlights. Campus police find you curled up under a desk. Your\n"
        "parents get an email. The dean wants a meeting. Try again.",
    ),
}

MAP_ART = """
            +-----------------+
            |   Server Room   |
            +--------+--------+
                     |
 +-------+   +-------+--------+   +---------------+
 |  Lab  |---|  Main Hallway  |---| Loading Dock  |
 +-------+   +-------+--------+   +---------------+
                     |       \\
            +--------+------+  [ FRONT DOORS ]
            | Vending Alcove|
            +---------------+
"""
