# Locked In: Finals Week   These are the things I'm writing right now. I hope this works. If it does, that's great; if not, ask what to do then.

CYSE 130 final project. You fell asleep in the engineering basement during finals, a bad security update locked the building, and campus police are coming. Get out before they show up.

**Team:** Abdulrahman Al Jabir, Manas Chovatia, Akar Jwanmery, Leandro Murillo, Achuta Tanniru

## How to run

```
python main.py
```

Needs Python 3.10+. Type the number of an option and hit Enter. Moving or doing stuff in a room costs a minute on the police timer, and you get sleepier as you go.

## Story paths

1. Keycard: get a quarter from Priya, beat the vending machine riddle, trade the granola bar to Pickles for the keycard, walk out the front door.
2. Hacker: find the sticky note in the lab and crack the terminal password in the server room.
3. Gary: drink the energy drink and help Gary push the floor buffer so he opens the loading dock.

## Endings

- Clean Escape: out the front doors with the keycard
- Unlock Everything: hack the terminal and cancel the lockdown
- Breakfast with Gary: help Gary, get pancakes
- Caught: timer runs out or stamina hits 0

## Locations / events

Basement Lab (start, lockdown alarm), Main Hallway, Vending Alcove, Server Room (terminal lockout if you fail), Loading Dock (Gary's deal). The police timer warns you at 10 and 5 minutes.

## NPCs

- Priya (sleepy TA): gives you a quarter, and if you give her an energy drink she tells you the cipher shift
- VEND-O-TRON 3000: takes your quarter and asks a riddle
- Pickles (raccoon): has Gary's stolen keycard, trades it for a granola bar
- Gary (janitor): tells you about Pickles, opens the dock if you help him

## Items

- quarter: pay the vending machine
- granola bar: trade to Pickles, or eat for +1 stamina
- energy drink: +3 stamina, or give to Priya for the hint
- sticky note: narrows the terminal shift down to 1-5
- keycard: opens the front doors

## Challenges

- Terminal hack: decode `FRIIHH` by guessing the Caesar shift in 3 tries. Win = hacker ending. Lose = terminal locks and police come 5 min sooner.
- Vending riddle: right answer gets you a granola bar and an energy drink. Wrong answer gets only the granola bar and -1 stamina.

## Cyber Pack

- Input validation: every prompt goes through `ask_choice()` or `ask_int()` in `security/security.py`. Bad input (letters, blanks, wrong numbers) just asks again, so the game doesn't crash.
- Save/load: saving writes `savegame.json` with a SHA-256 hash of the data. Loading recomputes the hash, and if someone edited the file it says it was tampered with and starts a new game. Try changing your stamina in the file and loading it.
