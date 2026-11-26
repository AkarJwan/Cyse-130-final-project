"""Cyber Pack 2: save/load with a SHA-256 tamper check (Mod 8 starter code)."""

import hashlib
import json
from pathlib import Path

SAVE_PATH = Path("savegame.json")


def _digest(state: dict) -> str:
    # sort_keys has to match on save AND load or every save looks tampered
    payload = json.dumps(state, indent=2, sort_keys=True)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def save_game(state: dict) -> bool:
    """Save game state with a tamper-detection hash. Returns True if it worked."""
    blob = {"data": state, "hash": _digest(state)}
    try:
        SAVE_PATH.write_text(json.dumps(blob, indent=2))
    except OSError as err:
        print(f"  Could not save: {err}")
        return False
    return True


def load_game() -> dict | None:
    """Load and verify. Returns None if tampered or missing."""
    if not SAVE_PATH.exists():
        print("  No save file found. Starting fresh.")
        return None
    try:
        blob = json.loads(SAVE_PATH.read_text())
        expected = blob["hash"]
        actual = _digest(blob["data"])
    except (OSError, ValueError, KeyError, TypeError) as err:  # ValueError covers bad JSON + bad bytes
        print(f"  WARNING: save file is broken ({type(err).__name__}). Starting fresh.")
        return None
    if actual != expected:
        print("  WARNING: save file looks tampered. Starting fresh.")
        return None
    return blob["data"]
