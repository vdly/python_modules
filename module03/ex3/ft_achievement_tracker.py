import random


ACHIEVEMENTS = [
    "Crafting Genius", "Strategist", "World Savior", "Speed Runner",
    "Survivor", "Master Explorer", "Treasure Hunter", "Unstoppable",
    "First Steps", "Collector Supreme", "Untouchable", "Sharp Mind",
    "Boss Slayer", "Hidden Path Finder"
]


def gen_player_achievements() -> set[str]:
    count = random.randint(5, 9)
    # count = random.randint(8, 14)
    tracked = random.sample(ACHIEVEMENTS, count)

    return set(tracked)


def ft_achievements_tracker() -> None:
    print("=== Achievement Tracker System ===")

    all_achievements = set(ACHIEVEMENTS)

    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()

    print("\nPlayer Alice:", alice)
    print("\nPlayer Bob:", bob)
    print("\nPlayer Charlie:", charlie)
    print("\nPlayer Dylan:", dylan)

    distinct = alice.union(bob, charlie, dylan)
    print("\nAll distinct achievements:", distinct)

    common = alice.intersection(bob, charlie, dylan)
    print("\nCommon achievements:", common)

    a_distinct = alice.difference(bob, charlie, dylan)
    print("\nOnly Alice has:", a_distinct)
    b_distinct = bob.difference(alice, charlie, dylan)
    print("\nOnly Bob has:", b_distinct)
    c_distinct = charlie.difference(bob, alice, dylan)
    print("\nOnly Charlie has:", c_distinct)
    d_distinct = dylan.difference(bob, charlie, alice)
    print("\nOnly Dylan has:", d_distinct)

    a_missing = all_achievements.difference(alice)
    print("\nAlice is missing:", a_missing)
    b_missing = all_achievements.difference(bob)
    print("\nBob is missing:", b_missing)
    c_missing = all_achievements.difference(charlie)
    print("\nCharlie is missing:", c_missing)
    d_missing = all_achievements.difference(dylan)
    print("\nDylan is missing:", d_missing)


if __name__ == "__main__":
    ft_achievements_tracker()
