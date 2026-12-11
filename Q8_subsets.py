# Q8. Subsets (power set)
# All subsets excluding the first element come before subsets including it.
def subsets(lst):
    if not lst:
        return [[]]

    without_first = subsets(lst[1:])
    with_first = [[lst[0]] + subset for subset in without_first]
    return without_first + with_first


if __name__ == "__main__":
    print(subsets([1, 2, 3]))
    # [[], [3], [2], [2, 3], [1], [1, 3], [1, 2], [1, 2, 3]]
