
class ScoreManager:
    def __init__(
        self,
        points_per_pacgum: int = 10,
        points_per_super_pacgum: int = 50,
        points_per_ghost: int = 200,
    ) -> None:
        self.score = 0

        self.points_per_pacgum = points_per_pacgum
        self.points_per_super_pacgum = points_per_super_pacgum
        self.points_per_ghost = points_per_ghost

    def add_points(self, points: int) -> None:
        self.score += points

    def collect_pacgum(self, pacgum_type: str) -> None:
        if pacgum_type == "normal":
            self.add_points(self.points_per_pacgum)

        elif pacgum_type == "super":
            self.add_points(self.points_per_super_pacgum)

    def collect_ghost(self) -> None:
        self.add_points(self.points_per_ghost)

    def collect_cherry(self, points: int) -> None:
        self.add_points(points)
