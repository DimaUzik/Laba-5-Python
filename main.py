"""Демонстраційний скрипт системи управління кіберспортивною командою."""
from src.coach import Coach
from src.player import Player
from src.staff import Staff
from src.team import TeamManager


def show(title, members):
    print(f"\n{title}")
    for member in members:
        print(f"  {member}")


def main():
    team = TeamManager("Cyber Wolves", budget=50000)
    team.add_member(Player("Олег Бондар", 19, 2000, "CS2", 72))
    team.add_member(Player("Ігор Мельник", 22, 2500, "CS2", 85))
    team.add_member(Player("Денис Ткачук", 20, 2200, "CS2", 64))
    team.add_member(Coach("Андрій Кравець", 40, 3000, "Тактика", 10))
    team.add_member(Staff("Марія Левченко", 28, 1800, "Аналітик", 80))

    print(team)
    show("Увесь склад:", team.sort_by("name"))
    show("Тільки гравці:", team.filter_by_role("Гравець"))
    show("Пошук за 'мель':", team.search("мель"))
    show("За зарплатою від 2200, від більшої до меншої:",
         sorted(team.filter_by_salary(min_salary=2200), key=lambda m: m.salary, reverse=True))

    print("\nГрупування за ролями:")
    for role, members in team.group_by_role().items():
        print(f"  {role}: {', '.join(m.name for m in members)}")

    print(f"\nСума зарплат: {team.total_salary()}")
    print(f"Сила команди до тренування: {team.team_strength()}")
    print(f"Приріст навички від тренування: +{team.organize_practice()}")
    print(f"Сила команди після тренування: {team.team_strength()}")

    won = team.participate_tournament(prize=20000, seed=7)
    print(f"\nТурнір: {'перемога' if won else 'поразка'}. {team}")
    print(f"Виплата зарплат: {team.pay_salaries()}. {team}")

    removed = team.remove_member("Денис Ткачук")
    print(f"\nВидалено: {removed.name}. {team}")
    print("repr гравця:", repr(removed))

    print("\nПоліморфізм, внесок кожного в силу команди:")
    for member in team.sort_by("score", reverse=True):
        print(f"  {member.role:<9} {member.name:<16} {member.performance_score()}")


if __name__ == "__main__":
    main()
