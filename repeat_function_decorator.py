# Write a decorator repeat(times) that calls the decorated function times times and returns a list of all the results. Use it as @repeat(times=3) on a greet(name) function.

from functools import wraps


def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            results = []

            for _ in range(times):
                result = func(*args, **kwargs)
                results.append(result)

            return results

        return wrapper

    return decorator


@repeat(times=3)
def greet(name):
    return f"Hello, {name}!"


if __name__ == "__main__":
    name = input("Enter your name: ")

    results = greet(name)

    print(results)
