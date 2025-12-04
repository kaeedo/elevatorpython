from parser import ParsedInput, parse


def simple_parse_test():
    actual = parse("1->2")
    assert actual == [ParsedInput(start=1, goal=2)]

    actual = parse("4->1")
    assert actual == [ParsedInput(start=4, goal=1)]

    actual = parse("5->11")
    assert actual == [ParsedInput(start=5, goal=11)]


def multi_parse_test():
    actual = parse("5->11,2->4")
    assert actual == [ParsedInput(start=5, goal=11), ParsedInput(start=2, goal=4)]

    actual = parse("")
    assert actual == []


if __name__ == "__main__":
    simple_parse_test()
    multi_parse_test()
    print("All good!")
