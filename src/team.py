import random
from collections import defaultdict

from .coach import Coach
from .player import Player
from .team_member import TeamMember


class TeamManager:
    """Менеджер, який керує складом кіберспортивної команди."""

    def __init__(self, name, budget=0):
        if budget < 0:
            raise ValueError("Бюджет не може бути від'ємним")
        self._name = name
        self._budget = budget
        self._members = []

    @property
    def name(self):
        return self._name

    @property
    def budget(self):
        return self._budget

    def __len__(self):
        return len(self._members)

    def add_member(self, member):
        """Додає учасника. Приймає лише об'єкти TeamMember."""
        if not isinstance(member, TeamMember):
            raise TypeError("Можна додати лише об'єкт TeamMember")
        if member in self._members:
            raise ValueError("Цей учасник уже є в команді")
        self._members.append(member)

    def remove_member(self, name):
        """Видаляє учасника за ім'ям і повертає його."""
        member = self.find_by_name(name)
        if member is None:
            raise KeyError(f"Учасника '{name}' не знайдено")
        self._members.remove(member)
        return member

    def find_by_name(self, name):
        """Шукає учасника за повним ім'ям без урахування регістру."""
        for member in self._members:
            if member.name.lower() == name.lower():
                return member
        return None

    def search(self, keyword):
        """Шукає учасників за частиною імені."""
        return [m for m in self._members if keyword.lower() in m.name.lower()]

    def filter_by_role(self, role):
        """Повертає учасників із заданою роллю."""
        return [m for m in self._members if m.role == role]

    def filter_by_salary(self, min_salary=0, max_salary=float("inf")):
        """Повертає учасників із зарплатою в заданих межах."""
        return [m for m in self._members if min_salary <= m.salary <= max_salary]

    def sort_by(self, key, reverse=False):
        """Сортує учасників за ключем: name, age, salary або score."""
        keys = {
            "name": lambda m: m.name,
            "age": lambda m: m.age,
            "salary": lambda m: m.salary,
            "score": lambda m: m.performance_score(),
        }
        if key not in keys:
            raise ValueError(f"Невідомий ключ сортування: {key}")
        return sorted(self._members, key=keys[key], reverse=reverse)

    def group_by_role(self):
        """Групує учасників за ролями."""
        groups = defaultdict(list)
        for member in self._members:
            groups[member.role].append(member)
        return dict(groups)

    def total_salary(self):
        """Рахує суму зарплат усієї команди."""
        return sum(m.salary for m in self._members)

    def team_strength(self):
        """Рахує загальну силу команди як суму внесків усіх учасників."""
        return sum(m.performance_score() for m in self._members)

    def organize_practice(self):
        """Проводить тренування: кожен гравець росте, тренери збільшують приріст."""
        players = [m for m in self._members if isinstance(m, Player)]
        coaches = [m for m in self._members if isinstance(m, Coach)]
        bonus = max((c.training_bonus() for c in coaches), default=1)
        for player in players:
            player.train(bonus)
        return bonus

    def participate_tournament(self, prize, seed=None):
        """Проводить турнір. Перемога залежить від сили команди і випадковості."""
        if prize < 0:
            raise ValueError("Приз не може бути від'ємним")
        if not self.filter_by_role("Гравець"):
            raise ValueError("У команді немає гравців")
        rng = random.Random(seed)
        chance = min(0.95, self.team_strength() / 500)
        won = rng.random() < chance
        if won:
            self._budget += prize
        return won

    def pay_salaries(self):
        """Виплачує зарплати з бюджету. Повертає суму виплат."""
        total = self.total_salary()
        if total > self._budget:
            raise ValueError("Бюджету не вистачає для виплати зарплат")
        self._budget -= total
        return total

    def __str__(self):
        return f"Команда {self.name}: {len(self)} учасників, бюджет {self.budget}"

    def __repr__(self):
        return f"TeamManager('{self.name}', {self.budget}, {self._members!r})"
