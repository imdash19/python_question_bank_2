# Given a function power(base, exponent), use functools.partial to create square() and cube() without writing new def statements. Then create parse_binary(), which converts a binary string to an integer, from the built-in int().

from functools import partial


def power(base, exponent):
    return base ** exponent


if __name__ == "__main__":
    square = partial(power, exponent=2)
    cube = partial(power, exponent=3)

    parse_binary = partial(int, base=2)

    num = int(input("Enter a number: "))
    binary = input("Enter a binary string: ")

    print("Square:", square(num))
    print("Cube:", cube(num))
    print("Binary to Integer:", parse_binary(binary))
