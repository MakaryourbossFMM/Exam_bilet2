def geet(name):
    """
    авуауауауацауауца
    qwewqweqwezxczxc.
    Если имя пустое или None — приветствует гостя.
    """
    if not name:  # сработает на None, '' и других "пустых" значениях
        return "Привет, гость!"
    return f"Привет, {name}!"


# Примеры использования:
if __name__ == "__main__":
    print(greet("Иван"))   # Привет, Иван!
    print(greet(""))        # Привет, гость!
    print(greet(None))      # Привет, гость!