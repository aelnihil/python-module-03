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
