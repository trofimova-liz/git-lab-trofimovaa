def implies(a, b):
    """Построить таблицу истинности импликации."""
    return int(not a or b)


if __name__ == "__main__":
    for a in range(2):
        for b in range(2):
            print(a, b, implies(a, b))
