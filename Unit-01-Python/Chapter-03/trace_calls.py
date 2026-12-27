"""Start with an ordinary function. Wrap it without changing its answer."""
from functools import wraps


def trace(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("enter", function.__name__)
        try:
            return function(*args, **kwargs)
        finally:
            print("leave", function.__name__)

    return wrapper


@trace
def average(values):
    if not values:
        raise ValueError("empty sample")
    return sum(values) / len(values)


if __name__ == "__main__":
    print(average([18, 24, 21, 97]))
    try:
        average([])
    except ValueError as exc:
        print("rejected:", exc)
