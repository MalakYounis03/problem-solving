def same_digits(x, y):
    x = str(x)
    y = str(y)

    if len(x) != len(y):
        return False

    return sorted(x) == sorted(y)

x = int(input())
y = int(input())

print(same_digits(x, y))