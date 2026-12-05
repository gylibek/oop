"""Тесты для product_category_project.shop."""

import pytest

from product_category_project.shop import (
    BaseProduct,
    Category,
    LawnGrass,
    Product,
    Smartphone,
)


# ---------------------------------------------------------------------------
# Фикстуры
# ---------------------------------------------------------------------------

@pytest.fixture
def reset_product_count():
    original = Category.product_count
    Category.product_count = 0
    yield
    Category.product_count = original


def make_product(
    name: str = "Телефон",
    description: str = "Смартфон",
    price: int = 50000,
    quantity: int = 5,
) -> Product:
    return Product(name, description, price, quantity)


# ---------------------------------------------------------------------------
# Базовые классы и наследование
# ---------------------------------------------------------------------------

def test_base_product_is_abstract():
    with pytest.raises(TypeError):
        BaseProduct("x", "y", 1, 1)  # type: ignore[abstract]


def test_product_is_subclass_of_base():
    assert issubclass(Product, BaseProduct)


def test_smartphone_is_subclass_of_product():
    assert issubclass(Smartphone, Product)


def test_lawn_grass_is_subclass_of_product():
    assert issubclass(LawnGrass, Product)


def test_mixin_prints_on_creation(capsys):
    Product("Товар", "Описание", 100, 1)
    captured = capsys.readouterr()
    assert "Создан объект класса Product" in captured.out


def test_mixin_prints_subclass_name(capsys):
    Smartphone("iPhone", "d", 100_000, 5, 98.5, "A3090", 256, "black")
    captured = capsys.readouterr()
    assert "Создан объект класса Smartphone" in captured.out


# ---------------------------------------------------------------------------
# Задание 1: ValueError при нулевом количестве
# ---------------------------------------------------------------------------

def test_product_zero_quantity_raises():
    with pytest.raises(ValueError) as exc_info:
        Product("Товар", "Описание", 100, 0)
    assert "Товар с нулевым количеством не может быть добавлен" in str(
        exc_info.value
    )


def test_product_negative_quantity_raises():
    with pytest.raises(ValueError):
        Product("Товар", "Описание", 100, -1)


def test_smartphone_zero_quantity_raises():
    with pytest.raises(ValueError):
        Smartphone("iPhone", "d", 100_000, 0, 98.5, "A3090", 256, "black")


def test_lawn_grass_zero_quantity_raises():
    with pytest.raises(ValueError):
        LawnGrass("Газон", "d", 500, 0, "Россия", "14 дней", "green")


def test_no_logging_on_failed_creation(capsys):
    """Если создание провалилось, миксин не должен ничего печатать."""
    with pytest.raises(ValueError):
        Product("Товар", "Описание", 100, 0)
    captured = capsys.readouterr()
    assert "Создан объект" not in captured.out


# ---------------------------------------------------------------------------
# Задание 2: average_price
# ---------------------------------------------------------------------------

def test_average_price_empty_category():
    category = Category("Пустая")
    assert category.average_price() == 0


def test_average_price_one_product():
    category = Category("Электроника")
    category.add_product(make_product(price=1000, quantity=5))
    assert category.average_price() == 1000


def test_average_price_multiple_products():
    category = Category("Электроника")
    category.add_product(make_product(price=1000, quantity=5))
    category.add_product(make_product(price=2000, quantity=3))
    category.add_product(make_product(price=3000, quantity=1))
    # (1000 + 2000 + 3000) / 3 = 2000
    assert category.average_price() == 2000


def test_average_price_uses_prices_not_total():
    """Средняя именно по ценам, а не по стоимости (price * quantity)."""
    category = Category("Электроника")
    category.add_product(make_product(price=100, quantity=100))
    category.add_product(make_product(price=200, quantity=1))
    # (100 + 200) / 2 = 150, а не (10000 + 200) / 2
    assert category.average_price() == 150


def test_average_price_after_add():
    category = Category("Электроника")
    assert category.average_price() == 0
    category.add_product(make_product(price=500, quantity=2))
    assert category.average_price() == 500


# ---------------------------------------------------------------------------
# Приватные атрибутыю
# ---------------------------------------------------------------------------

def test_product_price_is_private():
    product = make_product()
    with pytest.raises(AttributeError):
        _ = product.__price


def test_category_products_is_private():
    category = Category("Электроника")
    with pytest.raises(AttributeError):
        _ = category.__products


# ---------------------------------------------------------------------------
# add_product и product_count
# ---------------------------------------------------------------------------

def test_add_product_returns_none(reset_product_count):
    category = Category("Электроника")
    assert category.add_product(make_product()) is None


def test_add_product_increments_product_count(reset_product_count):
    category = Category("Электроника")
    category.add_product(make_product("Телефон"))
    category.add_product(make_product("Ноутбук"))
    assert Category.product_count == 2


def test_product_count_shared_between_instances(reset_product_count):
    a = Category("Электроника")
    b = Category("Бытовая техника")
    a.add_product(make_product("Телефон"))
    b.add_product(make_product("Чайник"))
    assert Category.product_count == 2


# ---------------------------------------------------------------------------
# Category.products
# ---------------------------------------------------------------------------

def test_products_getter_empty():
    assert Category("Электроника").products == ""


def test_products_getter_single_product():
    category = Category("Электроника")
    category.add_product(make_product("Телефон", price=50000, quantity=5))
    assert category.products == "Телефон, 50000 руб. Остаток: 5 шт.\n"


def test_products_getter_multiple_products():
    category = Category("Электроника")
    category.add_product(make_product("Телефон", price=50000, quantity=5))
    category.add_product(make_product("Ноутбук", price=100000, quantity=2))
    expected = (
        "Телефон, 50000 руб. Остаток: 5 шт.\n"
        "Ноутбук, 100000 руб. Остаток: 2 шт.\n"
    )
    assert category.products == expected


# ---------------------------------------------------------------------------
# Product.price: геттер и сеттер
# ---------------------------------------------------------------------------

def test_price_getter():
    assert make_product(price=50000).price == 50000


def test_price_setter_accepts_positive(monkeypatch):
    product = make_product(price=50000)
    monkeypatch.setattr("builtins.input", lambda _: "y")
    product.price = 55000
    assert product.price == 55000


def test_price_setter_rejects_zero(capsys):
    product = make_product(price=50000)
    product.price = 0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 50000


def test_price_setter_rejects_negative(capsys):
    product = make_product(price=50000)
    product.price = -100
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 50000


def test_price_setter_lower_confirmed(monkeypatch):
    product = make_product(price=50000)
    monkeypatch.setattr("builtins.input", lambda _: "y")
    product.price = 40000
    assert product.price == 40000


def test_price_setter_lower_declined(monkeypatch):
    product = make_product(price=50000)
    monkeypatch.setattr("builtins.input", lambda _: "n")
    product.price = 40000
    assert product.price == 50000


def test_price_setter_uppercase_y_accepted(monkeypatch):
    product = make_product(price=50000)
    monkeypatch.setattr("builtins.input", lambda _: "Y")
    product.price = 40000
    assert product.price == 40000


def test_price_setter_equal_price_no_prompt(monkeypatch):
    product = make_product(price=50000)

    def fail(_):
        raise AssertionError("input не должен вызываться при равной цене")

    monkeypatch.setattr("builtins.input", fail)
    product.price = 50000
    assert product.price == 50000


# ---------------------------------------------------------------------------
# Product.new_product
# ---------------------------------------------------------------------------

def test_new_product_creates_instance():
    data = {
        "name": "Телефон",
        "description": "Смартфон",
        "price": 50000,
        "quantity": 5,
    }
    product = Product.new_product(data)
    assert isinstance(product, Product)
    assert product.name == "Телефон"
    assert product.price == 50000
    assert product.quantity == 5


def test_new_product_merges_duplicate():
    existing = make_product("Телефон", price=50000, quantity=5)
    data = {
        "name": "Телефон",
        "description": "Новый",
        "price": 60000,
        "quantity": 3,
    }
    result = Product.new_product(data, products=[existing])
    assert result is existing
    assert existing.quantity == 8
    assert existing.price == 60000


def test_new_product_keeps_higher_price(monkeypatch):
    existing = make_product("Телефон", price=70000, quantity=5)
    data = {
        "name": "Телефон",
        "description": "Новый",
        "price": 60000,
        "quantity": 3,
    }
    monkeypatch.setattr("builtins.input", lambda _: "n")
    result = Product.new_product(data, products=[existing])
    assert result is existing
    assert existing.quantity == 8
    assert existing.price == 70000


def test_new_product_no_duplicate():
    existing = make_product("Телефон", price=50000, quantity=5)
    data = {
        "name": "Ноутбук",
        "description": "Игровой",
        "price": 100000,
        "quantity": 2,
    }
    result = Product.new_product(data, products=[existing])
    assert result is not existing
    assert result.name == "Ноутбук"
    assert existing.quantity == 5


# ---------------------------------------------------------------------------
# __str__ / __add__
# ---------------------------------------------------------------------------

def test_product_str():
    assert str(make_product("Телефон", price=80, quantity=15)) == (
        "Телефон, 80 руб. Остаток: 15 шт."
    )


def test_smartphone_str():
    phone = Smartphone("iPhone", "d", 100_000, 5, 98.5, "A3090", 256, "black")
    text = str(phone)
    for part in ("iPhone", "A3090", "black", "256", "100000 руб."):
        assert part in text


def test_lawn_grass_str():
    grass = LawnGrass("Газон", "d", 500, 100, "Россия", "14 дней", "green")
    text = str(grass)
    for part in ("Газон", "Россия", "14 дней", "green"):
        assert part in text


def test_category_str_empty():
    assert str(Category("Электроника")) == (
        "Электроника, количество продуктов: 0 шт."
    )


def test_category_str_sums_quantities():
    category = Category("Электроника")
    category.add_product(make_product("Телефон", quantity=5))
    category.add_product(make_product("Ноутбук", quantity=2))
    assert str(category) == "Электроника, количество продуктов: 7 шт."


def test_product_add():
    a = Product("A", "d", 100, 10)
    b = Product("B", "d", 200, 2)
    assert a + b == 1400
    assert b + a == 1400


def test_product_add_returns_int():
    a = Product("A", "d", 100, 10)
    b = Product("B", "d", 200, 2)
    result = a + b
    assert isinstance(result, int)
    assert result == 1400


def test_product_add_single_quantity():
    # Quantity=0 теперь запрещён, поэтому минимальная валидная — 1.
    a = Product("A", "d", 100, 1)
    b = Product("B", "d", 200, 3)
    assert a + b == 100 + 600


# ---------------------------------------------------------------------------
# Интеграционный сценарий
# ---------------------------------------------------------------------------

def test_full_scenario(reset_product_count):
    category = Category("Электроника")

    phone = Product.new_product(
        {"name": "Телефон", "description": "d", "price": 50000, "quantity": 5}
    )
    laptop = Product.new_product(
        {"name": "Ноутбук", "description": "d", "price": 100000, "quantity": 2}
    )

    category.add_product(phone)
    category.add_product(laptop)

    assert Category.product_count == 2
    assert str(category) == "Электроника, количество продуктов: 7 шт."
    assert phone + laptop == 50000 * 5 + 100000 * 2
    assert category.average_price() == (50000 + 100000) / 2
