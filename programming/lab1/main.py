def gcd(a, b):
    """Найти НОД двух целых чисел алгоритмом Евклида."""
    while b:
        a, b = b, a % b
    return abs(a)


if __name__ == "__main__":
    print(gcd(48, 18))
