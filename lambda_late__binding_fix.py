# The list [lambda x: x * i for i in range(1, 4)] is meant to hold three functions that multiply by 1, 2, and 3, but calling each one with 10 gives [30, 30, 30]. Explain the bug and fix it so the results are [10, 20, 30].

if __name__ == "__main__":
    functions = [lambda x, i=i: x * i for i in range(1, 4)]

    results = [func(10) for func in functions]

    print(results)
