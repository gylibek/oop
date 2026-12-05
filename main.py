"""Демонстрация работы магазина. Запуск: python main.py."""

from product_category_project.shop import (
    Category,
    LawnGrass,
    Product,
    Smartphone,
)


def main() -> None:
    # --- Демонстрация ValueError ---
    try:
        Product("Бесплатный товар", "Без остатка", 100, 0)
    except ValueError as error:
        print(f"Поймано исключение: {error}")

    # --- Товары ---
    phone = Smartphone(
        name="iPhone 15",
        description="Флагман Apple",
        price=100_000,
        quantity=10,
        efficiency=98.5,
        model="A3090",
        memory=256,
        color="black",
    )
    regular = Product("Чехол", "Силиконовый", 1_500, 50)
    grass = LawnGrass(
        name="Газонная трава",
        description="Универсальный газон",
        price=500,
        quantity=100,
        country="Россия",
        germination_period="14 дней",
        color="green",
    )

    # --- Категории ---
    electronics = Category("Электроника")
    electronics.add_product(phone)
    electronics.add_product(regular)

    garden = Category("Сад")
    garden.add_product(grass)

    empty = Category("Пустая")

    # --- Печать ---
    print("\n=== Электроника ===")
    print(electronics.products)
    print(electronics)
    print(f"Средняя цена: {electronics.average_price():.2f} руб.")

    print("\n=== Сад ===")
    print(garden.products)
    print(garden)
    print(f"Средняя цена: {garden.average_price():.2f} руб.")

    print("\n=== Пустая категория ===")
    print(empty)
    print(f"Средняя цена: {empty.average_price()}")

    # --- Сложение и счётчик ---
    print(f"\nСумма: {phone + regular} руб.")
    print(f"Всего товаров: {Category.product_count}")


if __name__ == "__main__":
    main()
