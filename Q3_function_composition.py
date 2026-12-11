# Q3. Functions as values (compose)
def compose(*functions):
    def composed(value):
        for function in reversed(functions):
            value = function(value)
        return value
    return composed


if __name__ == "__main__":
    result = compose(lambda x: x + 1, lambda x: x * 2)(5)
    print(result)  # 11
