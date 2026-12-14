class ScoreManager:
    """Manage the player's score and collectible point values.

    Stores the current score and provides methods to award points for
    collecting pacgums, ghosts and cherries.
    """
    def __init__(
        self,
        points_per_pacgum: int = 10,
        points_per_super_pacgum: int = 50,
        points_per_ghost: int = 200,
    ) -> None:
        """Initialize the score manager and point values.

        Args:
            points_per_pacgum: Points awarded for collecting a normal pacgum.
            points_per_super_pacgum: Points awarded for
                collecting a super pacgum.
            points_per_ghost: Points awarded for eating a frightened ghost.
        """
        self.score = 0

        self.points_per_pacgum = points_per_pacgum
        self.points_per_super_pacgum = points_per_super_pacgum
        self.points_per_ghost = points_per_ghost

    def add_points(self, points: int) -> None:
        """Add points to the current score.

        Args:
            points: Number of points to add.
        """
        self.score += points

    def collect_pacgum(self, pacgum_type: str) -> None:
        """Award points according to the type of collected pacgum.

        Args:
            pacgum_type: Type of pacgum collected. Supported values are
                "normal" and "super".
        """
        if pacgum_type == "normal":
            self.add_points(self.points_per_pacgum)

        elif pacgum_type == "super":
            self.add_points(self.points_per_super_pacgum)

    def collect_ghost(self) -> None:
        """Award points for eating a frightened ghost.
        """
        self.add_points(self.points_per_ghost)

    def collect_cherry(self, points: int) -> None:
        """Award points for collecting a cherry.

        Args:
            points: Number of points awarded for the collected cherry.
        """
        self.add_points(points)
