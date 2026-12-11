# Q10. Memoization and counting calls
from functools import lru_cache

naive_calls = 0


def fib(n):
    global naive_calls
    naive_calls += 1
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


memo_calls = 0
cache = {}


def fib_memo(n):
    global memo_calls
    memo_calls += 1

    if n in cache:
        return cache[n]
    if n < 2:
        result = n
    else:
        result = fib_memo(n - 1) + fib_memo(n - 2)

    cache[n] = result
    return result


# Challenge extension: functools.lru_cache
@lru_cache(maxsize=None)
def fib_lru(n):
    if n < 2:
        return n
    return fib_lru(n - 1) + fib_lru(n - 2)


if __name__ == "__main__":
    print("Naive:", fib(20), "using", naive_calls, "calls")
    print("Memo:", fib_memo(20), "using", memo_calls, "calls")

    fib_lru.cache_clear()
    print("lru_cache:", fib_lru(20))
    print("Cache info:", fib_lru.cache_info())

    print("Naive time complexity: O(2^n), due to repeated calculations.")
    print("Memoized time complexity: O(n), as each value is calculated once.")
