def count_words(line):
    """Подсчитать вхождения слов без учёта регистра."""
    import re
    result = {}
    for word in re.findall(r"[^\W\d_]+", line.casefold()):
        result[word] = result.get(word, 0) + 1
    return result


if __name__ == "__main__":
    print(count_words('Код, код! Тест.'))
