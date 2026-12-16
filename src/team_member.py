from abc import ABC, abstractmethod


class TeamMember(ABC):
    """Базовий абстрактний клас учасника кіберспортивної команди."""

    def __init__(self, name, age, salary):
        if not name or not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        if age < 14:
            raise ValueError("Вік має бути не менше 14 років")
        if salary < 0:
            raise ValueError("Зарплата не може бути від'ємною")
        self._name = name.strip()
        self._age = age
        self._salary = salary

    @property
    def name(self):
        return self._name

    @property
    def age(self):
        return self._age

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Зарплата не може бути від'ємною")
        self._salary = value

    @property
    @abstractmethod
    def role(self):
        """Назва ролі в команді."""

    @abstractmethod
    def performance_score(self):
        """Внесок учасника в силу команди."""

    def __str__(self):
        return f"{self.role}: {self.name}, {self.age} р., зарплата {self.salary}"

    def __repr__(self):
        return f"{type(self).__name__}('{self.name}', {self.age}, {self.salary})"
