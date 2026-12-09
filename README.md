# Locked In: Finals Week

A text-based adventure game in Python for CYSE 130. You fell asleep in the engineering basement during finals week, a buggy security update locked the building, and campus police are on the way. Get out before they arrive.

## Team

- Abdulrahman Al Jabir
- Manas Chovatia
- Akar Jwanmery
- Leandro Murillo
- Achuta Tanniru

## How to run

Python 3.10 or newer, no extra packages.

```
python main.py
```

Type the number of an option and press Enter. Actions inside a room cost 1 minute of the police timer. Map, inventory, items and saving are free. You lose 1 stamina every 6 actions from being sleepy, and at 0 stamina you pass out.

## Project layout

```
main.py                 start menu (new game / load game)
engine/state.py         GameState class (scene, inventory, flags, stamina, timer)
engine/game_engine.py   main loop, menu, routing between scenes
content/story.py        scenes and endings as dictionaries, map
content/npcs.py         the 4 NPCs as functions
systems/inventory.py    add / remove / show / use items
systems/challenges.py   the 2 challenges
security/security.py    ask_choice / ask_int input helpers
security/save_load.py   save and load with SHA-256 tamper check
```

## Content checklist

### Story paths

1. **Keycard path:** wake Priya for a quarter, beat VEND-O-TRON's riddle for a snack, trade the granola bar to Pickles the raccoon for Gary's stolen keycard, swipe out the front doors.
2. **Hacker path:** find Prof K's sticky note in the lab (and optionally bribe Priya with an energy drink for the hint), then crack the Caesar-cipher password on the server room terminal.
3. **Gary path:** get your stamina up (energy drink) and help Gary the janitor push the floor buffer up the ramp so he opens the loading dock.

### Endings

1. **Clean Escape:** you leave through the front doors with the keycard.
2. **Unlock Everything:** you hack the building control terminal and cancel the lockdown. IT offers you a job.
3. **Breakfast with Gary:** you help Gary and go get pancakes with him.
4. **Caught (fail ending):** the timer runs out or your stamina hits 0.

### Locations / events

- **Basement Lab B-12:** start. Lockdown alarm event, Priya, sticky note on the bench.
- **Main Hallway:** hub, front doors with the card reader.
- **Vending Alcove:** VEND-O-TRON 3000 and Pickles the raccoon.
- **Server Room:** admin terminal. Three wrong tries trigger a lockout event that moves the police 5 minutes closer.
- **Loading Dock:** Gary's offer.
- **Alarm countdown:** a 25 minute police timer with warnings at 10 and 5 minutes.

### NPCs

| NPC | What they do |
|---|---|
| Priya (sleepy TA) | Gives you a quarter in her sleep. If you give her an energy drink she tells you the cipher shift is 3. |
| VEND-O-TRON 3000 | Takes your quarter and asks a riddle (challenge 2). Right answer gives a granola bar and an energy drink. |
| Pickles (raccoon) | Has Gary's stolen keycard. Trades it for a granola bar. Say no and he steals the bar anyway. |
| Gary (night janitor) | Tells you Pickles stole his keycard. Offers to open the loading dock if you help him (needs 4 stamina). |

### Items

| Item | Used for |
|---|---|
| quarter | Paying VEND-O-TRON 3000 |
| granola bar | Trading to Pickles for the keycard, or eat it for +1 stamina |
| energy drink | +3 stamina (Gary path), or give it to Priya for the password hint |
| sticky note | Narrows the cipher shift to 1 to 5 on the terminal |
| keycard | Opens the front doors (Clean Escape ending) |

### Challenges

| Challenge | Success | Fail |
|---|---|---|
| Terminal hack: decode `FRIIHH` by picking the Caesar shift, 3 tries | Password `COFFEE` decodes, Unlock Everything ending | Terminal locks for good and the police timer drops 5 minutes |
| VEND-O-TRON riddle ("I have keys but open no locks...") | Granola bar + energy drink | Only a granola bar and -1 stamina |

## Cyber Pack

**Input validation.** Every prompt in the game goes through `ask_choice()` (for y/n and a/b/c answers) or `ask_int()` (for numbered menus) in `security/security.py`. They loop until they get a valid answer, so letters, blank lines, decimals, negative numbers and out-of-range numbers just re-prompt the player. Ctrl+D / end of input exits cleanly instead of crashing, and Ctrl+C is caught in `main.py`.

**Save / load with tamper check.** "Save Game" writes the game state to `savegame.json` together with a SHA-256 hash of the state (JSON with `sort_keys=True` so the hash is stable). On load the hash is computed again. If it does not match, or the file is empty or not valid JSON, the game prints a warning and starts fresh. To test it: save, change `"stamina"` in `savegame.json` by hand, then pick Load Game.

Limitation: the hash has no secret key, so someone who edits the file and recomputes the SHA-256 themselves could still get past the check. Using an HMAC with a secret key would fix that.
