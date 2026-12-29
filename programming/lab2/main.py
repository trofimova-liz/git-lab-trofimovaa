def median(values):
    """Вычислить медиану непустой последовательности."""
    if not values:
        raise ValueError("Пустая выборка")
    data = sorted(values)
    middle = len(data) // 2
    if len(data) % 2:
        return data[middle]
    return (data[middle - 1] + data[middle]) / 2


if __name__ == "__main__":
    print(median([8, 1, 3, 5]))
