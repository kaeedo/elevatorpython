from elevator import Elevator
from parser import ParsedInput, parse

elevator = Elevator()

elevator.show()
while True:
    print("Input next elevator requests (e.g. 6->4 or 3->5,8->3): ")
    inputs: list[ParsedInput] = parse(input())
    print(inputs)

    elevator.move_next(inputs)
    elevator.show()
