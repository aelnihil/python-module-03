import random
import typing


names: list[str] = ["bob", "dylan", "alice", "charlie"]
actions: list[str] = [
    "run", "eat", "sleep", "grab", "move", "climb", "swim", "use",
    "release"
]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        yield (random.choice(names), random.choice(actions))


def consume_event(
    events: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    for _ in range(len(events)):
        num: int = random.randint(0, len(events) - 1)
        tup: tuple[str, str] = events[num]
        del events[num]
        yield tup
