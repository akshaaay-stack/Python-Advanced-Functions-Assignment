# Q5. Decorator that counts calls
from functools import wraps
from time import perf_counter


def count_calls(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return function(*args, **kwargs)
    wrapper.calls = 0
    return wrapper


@count_calls
def sq(x):
    return x * x


# Challenge extension: timer decorator
def timer(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            print(f"{function.__name__} took {perf_counter() - start:.6f} seconds")
    return wrapper


# Demonstration of stacking decorators
@timer
@count_calls
def timed_square(x):
    return x * x


if __name__ == "__main__":
    sq(2)
    sq(3)
    sq(4)
    print(sq.calls, sq(5))  # 3 25

    print(timed_square(5))
    print("Calls:", timed_square.calls)
