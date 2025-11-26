def ends_with_gram(words: list[str]) -> list[str]:
    result = []
    for w in words:
        if w.lower().endswith("gram"):
            result.append(w)
    return result

words = ["telegram", "Instagram", "hello", "program", "diagram", "world"]
print(ends_with_gram(words))