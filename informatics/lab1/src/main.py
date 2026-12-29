def convert(n, base):
    """Перевести целое число в систему с основанием от 2 до 16."""
    if not 2 <= base <= 16:
        raise ValueError("Основание должно быть от 2 до 16")
    digits = ""
    value = abs(n)
    while value:
        value, remainder = divmod(value, base)
        digits = "0123456789ABCDEF"[remainder] + digits
    return ("-" if n < 0 else "") + (digits or "0")


if __name__ == "__main__":
    print(convert(42, 2))
