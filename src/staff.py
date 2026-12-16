from .team_member import TeamMember


class Staff(TeamMember):
    """Допоміжний персонал: аналітик, психолог тощо."""

    def __init__(self, name, age, salary, position, efficiency):
        super().__init__(name, age, salary)
        if not 1 <= efficiency <= 100:
            raise ValueError("Ефективність має бути від 1 до 100")
        self._position = position
        self._efficiency = efficiency

    @property
    def position(self):
        return self._position

    @property
    def efficiency(self):
        return self._efficiency

    @property
    def role(self):
        return "Персонал"

    def performance_score(self):
        return self._efficiency // 2

    def __str__(self):
        return f"{super().__str__()}, {self.position}, ефективність {self.efficiency}"

    def __repr__(self):
        return (f"Staff('{self.name}', {self.age}, {self.salary}, "
                f"'{self.position}', {self.efficiency})")
