# Write a decorator log_call that prints the function’s name and arguments before the call and its return value after the call. Apply it to add(a, b), and make sure the decorated function keeps its original __name__ and docstring.

from functools import wraps


def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Function Name:", func.__name__)
        print("Arguments:", args, kwargs)

        result = func(*args, **kwargs)

        print("Return Value:", result)

        return result

    return wrapper


@log_call
def add(a, b):
    """Returns the sum of two numbers."""
    return a + b


if __name__ == "__main__":
    result = add(10, 20)

    print("Function __name__:", add.__name__)
    print("Function docstring:", add.__doc__)
