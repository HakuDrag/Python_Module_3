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

    def add_achievement(self, achievement: str) -> None:
        self._achievements.add(achievement)

    def show(self) -> None:
        print(f"Player {self._name}: {self._achievements}")


def gen_player_achievements() -> set[str]:
    count = random.randint(len(ACHIEVEMENTS) // 3, len(ACHIEVEMENTS) * 2 // 3)
    return set(random.sample(ACHIEVEMENTS, count))


def test_players_achievements() -> None:
    print("=== Achievement Tracker System ===\n")

    players = [
        Player("Alice", gen_player_achievements()),
        Player("Bob", gen_player_achievements()),
        Player("Charlie", gen_player_achievements()),
        Player("Dylan", gen_player_achievements()),
    ]
    for player in players:
        player.show()

    for player in players:
        all_sets = [player.get_achievements()]
    all_distinct: set[str] = set().union(*all_sets)
    print(f"All distinct achievements: {all_distinct}")

    common: set[str] = set.intersection(*all_sets)
    print(f"Common achievements: {common}")

    for player in players:
        own = player.get_achievements()
        for s in all_sets:
            if s is not own:
                others = set().union(*s)
        only = own.difference(others)
        print(f"Only {player.get_name()} has: {only}")

    all_achievements = set(ACHIEVEMENTS)
    for player in players:
        missing = all_achievements.difference(player.get_achievements())
        print(f"{player.get_name()} is missing: {missing}")


if __name__ == "__main__":
    test_players_achievements()
