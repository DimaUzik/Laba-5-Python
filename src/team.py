from .team_member import TeamMember


class TeamManager:
    """Менеджер, який керує складом кіберспортивної команди."""

    def __init__(self, name):
        self._name = name
        self._members = []

    @property
    def name(self):
        return self._name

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

    def __str__(self):
        return f"Команда {self.name}: {len(self)} учасників"

    def __repr__(self):
        return f"TeamManager('{self.name}', {self._members!r})"
