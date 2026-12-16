from .team_member import TeamMember


class Coach(TeamMember):
    """Тренер зі спеціалізацією та досвідом роботи."""

    def __init__(self, name, age, salary, specialization, experience_years):
        super().__init__(name, age, salary)
        if experience_years < 0:
            raise ValueError("Досвід не може бути від'ємним")
        self._specialization = specialization
        self._experience_years = experience_years

    @property
    def specialization(self):
        return self._specialization

    @property
    def experience_years(self):
        return self._experience_years

    @property
    def role(self):
        return "Тренер"

    def training_bonus(self):
        """Скільки додаткових очок навички тренер дає за тренування."""
        return 1 + self._experience_years // 5

    def performance_score(self):
        return min(100, 40 + self._experience_years * 3)

    def __str__(self):
        return f"{super().__str__()}, {self.specialization}, досвід {self.experience_years} р."

    def __repr__(self):
        return (f"Coach('{self.name}', {self.age}, {self.salary}, "
                f"'{self.specialization}', {self.experience_years})")
