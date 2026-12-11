# Q7. Permutations of a string with distinct characters
def perms(s):
    if len(s) <= 1:
        return [s]

    result = []
    for index, char in enumerate(s):
        remaining = s[:index] + s[index + 1:]
        for suffix in perms(remaining):
            result.append(char + suffix)
    return result


# Challenge extension: handle repeated characters without duplicate results
def perms_unique(s):
    if len(s) <= 1:
        return [s]

    result = []
    used = set()
    for index, char in enumerate(s):
        if char in used:
            continue
        used.add(char)
        remaining = s[:index] + s[index + 1:]
        for suffix in perms_unique(remaining):
            result.append(char + suffix)
    return result


if __name__ == "__main__":
    print(perms("abc"))
    print(len(perms("abcd")))  # 24
    print(perms_unique("aab"))  # ['aab', 'aba', 'baa']
