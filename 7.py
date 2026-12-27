def batch_generator(iterable, size):
    """Лениво разбивает последовательность на подсписки длины size."""
    batch = []
    for item in iterable:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:          # последний неполный батч
        yield batch

# Пример
data = [1, 2, 3, 4, 5, 6, 7]
for part in batch_generator(data, 3):
    print(part)