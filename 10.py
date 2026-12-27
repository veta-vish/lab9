def is_prime(n):
    """Проверка числа на простоту."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def prime_generator():
    """Бесконечный генератор простых чисел."""
    n = 2
    while True:
        if is_prime(n):
            yield n
        n += 1

gen = prime_generator()

print("Первые 20 простых чисел:")
for _ in range(20):
    print(next(gen), end=" ")
print()