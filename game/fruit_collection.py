class FruitCollection:
    """Track unlocked fruits and their total collection count."""

    def __init__(self) -> None:
        self.fruits: dict[str, int] = {}

    def unlock(self, fruit_name: str) -> None:
        """Unlock a fruit without resetting its collection count."""
        if fruit_name not in self.fruits:
            self.fruits[fruit_name] = 0

    def collect(self, fruit_name: str) -> None:
        """Increment the count of an unlocked fruit."""
        if fruit_name in self.fruits:
            self.fruits[fruit_name] += 1
