# Инвентарь: товар -> количество
inventory = {}

def add_item(name, qty):
    """Добавить товар или увеличить количество."""
    inventory[name] = inventory.get(name, 0) + qty
    print(f"Добавлено: {name} +{qty}. Теперь: {inventory[name]}")

def remove_item(name):
    """Удалить товар из инвентаря."""
    if name in inventory:
        qty = inventory.pop(name)
        print(f"Удалено: {name} ({qty} шт.)")
        return True
    print(f"Товар не найден: {name}")
    return False

def update_item(name, qty):
    """Установить точное количество товара."""
    inventory[name] = qty
    print(f"Обновлено: {name} = {qty}")

def show():
    print("Инвентарь:")
    for name, qty in inventory.items():
        print(f"  {name}: {qty}")

# Пример
add_item("яблоко", 10)
add_item("банан", 5)
update_item("яблоко", 7)
remove_item("банан")
show()