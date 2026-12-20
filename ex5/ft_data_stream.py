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


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    ten_tuples: list[tuple[str, str]] = []
    stream: typing.Generator[tuple[str, str], None, None] = gen_event()
    for i in range(1000):
        name, action = next(stream)
        print(f"Event {i}: Player {name} did action {action}")

    for i in range(10):
        ten_tuples += [next(stream)]

    print(f"Built list of 10 events: {ten_tuples}")
    gen: typing.Generator[tuple[str, str], None, None] = consume_event(
        ten_tuples
    )
    for event in gen:
        print(f"Got event from list: {event}")
        print(f"Remains in list: {ten_tuples}")
