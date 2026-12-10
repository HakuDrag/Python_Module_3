import random


ACHIEVEMENTS = [
    "Crafting Genius",
    "World Savior",
    "Master Explorer",
    "Collector Supreme",
    "Untouchable",
    "Boss Slayer",
    "Strategist",
    "Speed Runner",
    "Survivor",
    "Treasure Hunter",
    "First Steps",
    "Sharp Mind",
    "Unstoppable",
    "Hidden Path Finder",
]


class Player:
    def __init__(self, name: str, achievements: set[str]) -> None:
        self._name = name
        self._achievements: set[str] = set(achievements)

    def get_name(self) -> str:
        return self._name

    def get_achievements(self) -> set[str]:
        return self._achievements

    def show(self) -> None:
        print(f"Player {self._name}: {self._achievements}")


def gen_player_achievements() -> set[str]:
    count = random.randint(1, len(ACHIEVEMENTS))
    choose = random.sample(ACHIEVEMENTS, count)
    return set(choose)


def test_players_achievements() -> None:
    print("=== Achievement Tracker System ===\n")

    players = [
        Player("Alice", gen_player_achievements()),
        Player("Bob", gen_player_achievements()),
        Player("Charlie", gen_player_achievements()),
        Player("Dylan", gen_player_achievements())
    ]

    for player in players:
        player.show()

    all_achievements: list[str] = []
    for player in players:
        all_achievements.extend(player.get_achievements())

    distinct: set[str] = set().union(all_achievements)
    print(f"All distinct achievements: {distinct}\n")

    common: set[str] = set().intersection(all_achievements)
    print(f"Common achievements: {common}\n")

    for player in players:
        own = player.get_achievements()
        others: set[str] = set()
        for achievement in all_achievements:
            if achievement != own:
                others = others.union(achievement)
        only = own.difference(others)
        print(f"Only {player.get_name()} has: {only}")

    achievements = set(ACHIEVEMENTS)
    for player in players:
        missing = achievements.difference(player.get_achievements())
        print(f"{player.get_name()} is missing: {missing}")


if __name__ == "__main__":
    test_players_achievements()
