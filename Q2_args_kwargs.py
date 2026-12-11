# Q2. *args and **kwargs together
def report(title, *items, sep=", ", **flags):
    result = f"{title}: {sep.join(str(item) for item in items)}"
    if flags:
        extra = " ".join(
            f"{key}={value}" for key, value in sorted(flags.items())
        )
        result += f" | {extra}"
    return result


if __name__ == "__main__":
    print(report("Fruits", "apple", "kiwi"))
    print(report("Nums", 1, 2, 3, sep="-", sorted=True, top=2))
