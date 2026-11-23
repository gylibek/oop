"""Демонстрационный запуск магазина."""

from product_category_project.shop import (Category, LawnGrass, Product,
                                           Smartphone)

if __name__ == "__main__":
    category = Category("Электроника")

    phone = Smartphone(
        "iPhone 15", "Флагман", 80000, 3,
        9.5, "15 Pro", 256, "Чёрный",
    )
    grass = LawnGrass(
        "Газон", "Трава газонная", 500, 100,
        "Россия", "10 дней", "Зелёный",
    )
    product = Product("Ноутбук", "Игровой", 100000, 2)

    category.add_product(phone)
    category.add_product(grass)
    category.add_product(product)

    print("--- Содержимое категории ---")
    print(category.products)
    print("--- Сводка ---")
    print(category)
    print("Сумма двух смартфонов:", phone + phone)

    # Ожидаемое поведение: попытка сложить разные типы -> TypeError
    try:
        _ = phone + grass
    except TypeError as exc:
        print("Ожидаемая ошибка сложения:", exc)
