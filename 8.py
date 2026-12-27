def invert_dict(d):
    """Меняет ключи и значения местами.
    Если значение повторяется, храним список ключей.
    """
    return {value: [key for key, val in d.items() if val == value]
            for value in set(d.values())}

# Пример
original = {"Иван": 25, "Мария": 22, "Пётр": 25}
print(invert_dict(original))