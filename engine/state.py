"""Everything the game needs to remember lives in one GameState object."""

START_SCENE = "lab"
START_STAMINA = 3
START_MINUTES = 25  # minutes until campus police show up
MAX_STAMINA = 6


class GameState:
    def __init__(self):
        self.scene = START_SCENE
        self.inventory = []
        self.flags = {}
        self.stamina = START_STAMINA
        self.minutes_left = START_MINUTES
        self.moves = 0

    def has(self, item: str) -> bool:
        return item in self.inventory

    def flag(self, name: str) -> bool:
        return self.flags.get(name, False)

    def set_flag(self, name: str, value: bool = True) -> None:
        self.flags[name] = value

    def change_stamina(self, amount: int) -> None:
        self.stamina = max(0, min(MAX_STAMINA, self.stamina + amount))

    def to_dict(self) -> dict:
        return {
            "scene": self.scene,
            "inventory": list(self.inventory),
            "flags": dict(self.flags),
            "stamina": self.stamina,
            "minutes_left": self.minutes_left,
            "moves": self.moves,
        }

    @classmethod
    def from_dict(cls, data: dict, valid_scenes) -> "GameState":
        """Rebuild a state from a save. Anything that looks wrong falls back to the default."""
        state = cls()
        if not isinstance(data, dict):
            return state
        if data.get("scene") in valid_scenes:
            state.scene = data["scene"]
        if isinstance(data.get("inventory"), list):
            state.inventory = [i for i in data["inventory"] if isinstance(i, str)]
        if isinstance(data.get("flags"), dict):
            state.flags = {k: bool(v) for k, v in data["flags"].items()}
        for field in ("stamina", "minutes_left", "moves"):
            value = data.get(field)
            if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
                setattr(state, field, value)
        state.stamina = min(state.stamina, MAX_STAMINA)
        return state
