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
]


class Player:
    def __init__(self, name: str, achievements: set[str]):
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
    
    
    


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    gen_player_achievements()