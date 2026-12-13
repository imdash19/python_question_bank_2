# Write a function make_counter() that returns an inner function. Each call to the inner function should return the next number in a count starting at 1, and two counters made by separate calls to make_counter() must count independently.

def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


if __name__ == "__main__":
    counter1 = make_counter()
    counter2 = make_counter()

    print("Counter 1:", counter1())
    print("Counter 1:", counter1())
    print("Counter 1:", counter1())

    print("Counter 2:", counter2())
    print("Counter 2:", counter2())

    print("Counter 1:", counter1())
