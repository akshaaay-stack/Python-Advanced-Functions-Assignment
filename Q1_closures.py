# Q1. Closures (function factories)
def make_counter(start=0, step=1):
    value = start

    def counter():
        nonlocal value
        current = value
        value += step
        return current

    return counter


if __name__ == "__main__":
    a = make_counter()
    b = make_counter(10, 5)
    print(a(), a(), a(), b(), b(), a())  # 0 1 2 10 15 3
