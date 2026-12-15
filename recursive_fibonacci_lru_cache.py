# Write a recursive Fibonacci function fib(n) and decorate it with functools.lru_cache so that fib(50) returns instantly. Print the result and the cache statistics.

from functools import lru_cache


@lru_cache(maxsize=None)
def fib(n):
    if n <= 1:
        return n

    return fib(n - 1) + fib(n - 2)


if __name__ == "__main__":
    n = 50

    result = fib(n)

    print("Fibonacci number:", result)
    print("Cache Statistics:", fib.cache_info())
