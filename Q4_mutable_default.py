# Q4. Mutable default trap

# Naive version: this list is shared between calls.
def add_item_naive(item, bag=[]):
    bag.append(item)
    return bag


# Correct version: use None as the default sentinel.
def add_item(item, bag=None):
    if bag is None:
        bag = []
    bag.append(item)
    return bag


if __name__ == "__main__":
    print("Naive version (shared list):")
    print(add_item_naive(1))
    print(add_item_naive(2))

    print("Correct version:")
    print(add_item(1), add_item(2), add_item(3, [9]))
    # [1] [2] [9, 3]

    print("Explanation: default arguments are created once, so a mutable list is reused.")
