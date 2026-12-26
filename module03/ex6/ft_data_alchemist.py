import random


PLAYERS = [
    'Alice', 'bob', 'Charlie', 'dylan', 'Emma',
    'Gregory', 'john', 'kevin', 'Liam'
]


def ft_data_alchemist() -> None:
    print("=== Game Data Alchemist ===")

    all_caps = [player.capitalize() for player in PLAYERS]
    caps = [player for player in PLAYERS if player == player.capitalize()]
    score = {player: random.randint(0, 1000) for player in all_caps}
    average = sum(score.values()) / len(score)
    high_score = {name: pts for name, pts in score.items() if pts > average}

    print("\nInitial list of players:", PLAYERS)
    print("\nNew list with all names capitalized:", all_caps)
    print("\nNew list of capitalized names only:", caps)
    print("\nScore dict:", score)
    print("\nScore average is", round(average, 2))
    print("\nHigh scores:", high_score)


if __name__ == "__main__":
    ft_data_alchemist()
