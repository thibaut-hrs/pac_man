class FruitCollection:
    """Track unlocked fruits and their total collection counts.

    Each fruit is stored with its collection count. Unlocking a fruit
    initializes its count without resetting an existing count.
    """

    def __init__(self) -> None:
        """Initialize an empty fruit collection."""
        self.fruits: dict[str, int] = {}

    def unlock(self, fruit_name: str) -> None:
        """Unlock a fruit without resetting its collection count.

        If the fruit has not already been unlocked, its collection count
        is initialized to zero.

        Args:
            fruit_name: Name of the fruit to unlock.
        """
        if fruit_name not in self.fruits:
            self.fruits[fruit_name] = 0

    def collect(self, fruit_name: str) -> None:
        """Increment the collection count of an unlocked fruit.

        The count is only incremented if the fruit has already been unlocked.

        Args:
            fruit_name: Name of the collected fruit.
        """
        if fruit_name in self.fruits:
            self.fruits[fruit_name] += 1
