def gcd(a, b):
    """Найти НОД двух целых чисел алгоритмом Евклида."""
    while b:
        a, b = b, a % b
    return abs(a)
