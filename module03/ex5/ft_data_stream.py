from typing import Generator
import random


PLAYERS = ["alice", "bob", "charlie", "dylan"]
ACTIONS = ["run", "eat", "sleep", "grab", "swim",
           "move", "climb", "release", "use"]


def gen_event() -> Generator[tuple[str, str]]:
    while True:
        player = random.choice(PLAYERS)
        action = random.choice(ACTIONS)
        yield (player, action)


def consume_event(
    events: list[tuple[str, str]]
) -> Generator[tuple[str, str], None, None]:
    while events:
        index = random.randrange(len(events))
        removed = events.pop(index)
        yield removed


def ft_data_stream() -> None:
    generated = gen_event()
    for i in range(1000):
        name, action = next(generated)
        print(f"Event {i}: Player {name} did action {action}")

    events: list[tuple[str, str]] = []
    for _ in range(10):
        events.append(next(generated))
    print("Built list of 10 events", events)

    for event in consume_event(events):
        print("Got event from list:", event)
        print("Remains in list:", events)


if __name__ == "__main__":
    ft_data_stream()
