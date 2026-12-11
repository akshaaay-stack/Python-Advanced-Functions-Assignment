# Q6. Flatten a nested list
def flat(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flat(item))
        else:
            result.append(item)
    return result


if __name__ == "__main__":
    print(flat([1, [2, [3, 4], 5], [[6]], 7]))
    # [1, 2, 3, 4, 5, 6, 7]
    print(flat([]))  # []
