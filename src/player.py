from .team_member import TeamMember


class Player(TeamMember):
    """Кіберспортсмен з ігровою дисципліною та рівнем навичок."""

    def __init__(self, name, age, salary, game, skill):
        super().__init__(name, age, salary)
        if not 1 <= skill <= 100:
            raise ValueError("Навичка має бути від 1 до 100")
        self._game = game
        self._skill = skill

    @property
    def game(self):
        return self._game

    @property
    def skill(self):
        return self._skill

    @property
    def role(self):
        return "Гравець"

    def train(self, points=1):
        """Підвищує навичку гравця, максимум 100."""
        self._skill = min(100, self._skill + points)

    def performance_score(self):
        return self._skill

    def __str__(self):
        return f"{super().__str__()}, {self.game}, навичка {self.skill}"

    def __repr__(self):
        return f"Player('{self.name}', {self.age}, {self.salary}, '{self.game}', {self.skill})"
