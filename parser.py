from dataclasses import dataclass


@dataclass(frozen=True)
class ParsedInput:
    start: int
    goal: int


def parse(input) -> list[ParsedInput]:
    if input == "":
        return []

    parts = input.split(",")

    return list(map(_parse_single, parts))


def _parse_single(input) -> ParsedInput:
    parts = input.split("->")

    pi = ParsedInput(start=int(parts[0]), goal=int(parts[1]))

    return pi
