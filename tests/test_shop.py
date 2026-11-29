"""Тесты для product_category_project.shop."""

import pytest

from product_category_project.shop import (BaseProduct, Category, LawnGrass,
                                           Product, ReprMixin, Smartphone)

# ---------------------------------------------------------------------------
# Фикстуры и фабрики
# ---------------------------------------------------------------------------


@pytest.fixture
def reset_product_count():
    original = Category.product_count
    Category.product_count = 0
    yield
    Category.product_count = original


def make_product(
    name="Телефон",
    description="Смартфон",
    price=50000,
    quantity=5,
):
    return Product(name, description, price, quantity)


def make_smartphone(
    name="iPhone",
    description="Смартфон",
    price=80000,
    quantity=3,
    efficiency=9.5,
    model="15 Pro",
    memory=256,
    color="Чёрный",
):
    return Smartphone(
        name, description, price, quantity,
        efficiency=efficiency, model=model,
        memory=memory, color=color,
    )


def make_lawn_grass(
    name="Газон",
    description="Трава газонная",
    price=500,
    quantity=100,
    country="Россия",
    germination_period="10 дней",
    color="Зелёный",
):
    return LawnGrass(
        name, description, price, quantity,
        country=country,
        germination_period=germination_period,
        color=color,
    )


# ---------------------------------------------------------------------------
# Задание 1: BaseProduct и иерархия
# ---------------------------------------------------------------------------

def test_base_product_is_abstract():
    with pytest.raises(TypeError):
        BaseProduct("x", "y", 100, 1)


def test_base_product_is_abc():
    from abc import ABC
    assert issubclass(BaseProduct, ABC)


def test_smartphone_inherits_only_from_product():
    assert Smartphone.__bases__ == (Product,)


def test_lawn_grass_inherits_only_from_product():
    assert LawnGrass.__bases__ == (Product,)


def test_product_inherits_from_base_product():
    assert issubclass(Product, BaseProduct)


def test_base_product_declares_abstract_str():
    assert "__str__" in BaseProduct.__abstractmethods__


def test_base_product_declares_abstract_add():
    assert "__add__" in BaseProduct.__abstractmethods__


def test_smartphone_inherits_base_functionality():
    phone = make_smartphone(name="iPhone", price=80000, quantity=3)
    assert phone.name == "iPhone"
    assert phone.price == 80000
    assert phone.quantity == 3
    assert str(phone) == "iPhone, 80000 руб. Остаток: 3 шт."


def test_lawn_grass_inherits_base_functionality():
    grass = make_lawn_grass(name="Газон", price=500, quantity=100)
    assert grass.name == "Газон"
    assert grass.price == 500
    assert str(grass) == "Газон, 500 руб. Остаток: 100 шт."


# ---------------------------------------------------------------------------
# Задание 2: миксин печатает repr при создании
# ---------------------------------------------------------------------------

def test_repr_mixin_in_product_mro():
    assert ReprMixin in Product.__mro__


def test_repr_mixin_in_smartphone_mro():
    assert ReprMixin in Smartphone.__mro__


def test_repr_mixin_in_lawn_grass_mro():
    assert ReprMixin in LawnGrass.__mro__


def test_mixin_prints_on_product_creation(capsys):
    Product("Продукт1", "Описание продукта", 1200, 10)
    captured = capsys.readouterr()

    expected = "Product('Продукт1', 'Описание продукта', 1200, 10)"
    assert captured.out.strip() == expected


def test_mixin_prints_on_smartphone_creation(capsys):
    Smartphone(
        "iPhone", "Смартфон", 80000, 3,
        9.5, "15 Pro", 256, "Чёрный",
    )
    captured = capsys.readouterr()

    expected = (
        "Smartphone('iPhone', 'Смартфон', 80000, 3, "
        "9.5, '15 Pro', 256, 'Чёрный')"
    )
    assert captured.out.strip() == expected


def test_mixin_prints_on_lawn_grass_creation(capsys):
    LawnGrass(
        "Газон", "Трава", 500, 100,
        "Россия", "10 дней", "Зелёный",
    )
    captured = capsys.readouterr()

    expected = (
        "LawnGrass('Газон', 'Трава', 500, 100, "
        "'Россия', '10 дней', 'Зелёный')"
    )
    assert captured.out.strip() == expected


def test_mixin_prints_per_instance(capsys):
    Product("A", "d", 100, 1)
    Product("B", "d", 200, 2)
    captured = capsys.readouterr()

    lines = captured.out.strip().splitlines()
    assert len(lines) == 2
    assert "Product('A', 'd', 100, 1)" == lines[0]
    assert "Product('B', 'd', 200, 2)" == lines[1]


def test_mixin_repr_format_public():
    product = Product("Продукт1", "Описание", 1200, 10)
    # repr доступен как магический метод независимо от print при создании
    assert repr(product) == "Product('Продукт1', 'Описание', 1200, 10)"


# ---------------------------------------------------------------------------
# Приватные атрибуты
# ---------------------------------------------------------------------------

def test_category_products_is_private():
    with pytest.raises(AttributeError):
        _ = Category("Электроника").__products


# ---------------------------------------------------------------------------
# Category.add_product и product_count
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
    a = Category("A")
    b = Category("B")
    a.add_product(make_product("Телефон"))
    b.add_product(make_product("Чайник"))
    assert Category.product_count == 2


def test_add_product_accepts_smartphone(reset_product_count):
    category = Category("Электроника")
    category.add_product(make_smartphone())
    assert Category.product_count == 1


def test_add_product_accepts_lawn_grass(reset_product_count):
    category = Category("Сад")
    category.add_product(make_lawn_grass())
    assert Category.product_count == 1


@pytest.mark.parametrize(
    "bad_value",
    [42, "строка", None, 3.14, [1, 2], object()],
)
def test_add_product_rejects_non_product(reset_product_count, bad_value):
    category = Category("Электроника")
    with pytest.raises(TypeError):
        category.add_product(bad_value)
    assert Category.product_count == 0


def test_add_product_rejects_base_product(reset_product_count):
    category = Category("Электроника")
    with pytest.raises(TypeError):
        category.add_product(BaseProduct.__new__(BaseProduct))


# ---------------------------------------------------------------------------
# Category.products и Category.__str__
# ---------------------------------------------------------------------------

def test_products_getter_empty():
    assert Category("Электроника").products == ""


def test_products_getter_multiple_products():
    category = Category("Электроника")
    category.add_product(make_product("Телефон", price=50000, quantity=5))
    category.add_product(make_product("Ноутбук", price=100000, quantity=2))

    expected = (
        "Телефон, 50000 руб. Остаток: 5 шт.\n"
        "Ноутбук, 100000 руб. Остаток: 2 шт.\n"
    )
    assert category.products == expected


def test_products_getter_uses_product_str():
    category = Category("Электроника")
    product = make_product("Телефон", price=50000, quantity=5)
    category.add_product(product)
    assert category.products == f"{product}\n"


def test_category_str_empty():
    expected = "Электроника, количество продуктов: 0 шт."
    assert str(Category("Электроника")) == expected


def test_category_str_sums_quantities_not_positions():
    category = Category("Электроника")
    category.add_product(make_product("Телефон", quantity=5))
    category.add_product(make_product("Ноутбук", quantity=2))
    expected = "Электроника, количество продуктов: 7 шт."
    assert str(category) == expected


# ---------------------------------------------------------------------------
# Product.price — геттер и сеттер
# ---------------------------------------------------------------------------

def test_price_getter_returns_initial_value():
    assert make_product(price=50000).price == 50000


def test_price_setter_accepts_positive(monkeypatch):
    product = make_product(price=50000)
    monkeypatch.setattr("builtins.input", lambda _: "y")
    product.price = 55000
    assert product.price == 55000


def test_price_setter_rejects_zero(capsys):
    product = make_product(price=50000)
    capsys.readouterr()  # очищаем вывод миксина
    product.price = 0
    captured = capsys.readouterr()
    msg = "Цена не должна быть нулевая или отрицательная"
    assert msg in captured.out
    assert product.price == 50000


def test_price_setter_rejects_negative(capsys):
    product = make_product(price=50000)
    capsys.readouterr()
    product.price = -100
    captured = capsys.readouterr()
    msg = "Цена не должна быть нулевая или отрицательная"
    assert msg in captured.out
    assert product.price == 50000


def test_price_setter_lower_price_confirmed(monkeypatch):
    product = make_product(price=50000)
    monkeypatch.setattr("builtins.input", lambda _: "y")
    product.price = 40000
    assert product.price == 40000


def test_price_setter_lower_price_declined(monkeypatch):
    product = make_product(price=50000)
    monkeypatch.setattr("builtins.input", lambda _: "n")
    product.price = 40000
    assert product.price == 50000


def test_price_setter_equal_price_no_prompt(monkeypatch):
    product = make_product(price=50000)

    def fail_input(_):
        raise AssertionError("input не должен вызываться при равной цене")

    monkeypatch.setattr("builtins.input", fail_input)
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
    assert (
        product.name,
        product.description,
        product.price,
        product.quantity,
    ) == ("Телефон", "Смартфон", 50000, 5)


def test_new_product_merges_duplicate():
    existing = make_product("Телефон", price=50000, quantity=5)
    data = {
        "name": "Телефон",
        "description": "Смартфон",
        "price": 60000,
        "quantity": 3,
    }
    result = Product.new_product(data, [existing])
    assert result is existing
    assert existing.quantity == 8
    assert existing.price == 60000


def test_new_product_keeps_higher_price_on_duplicate(monkeypatch):
    existing = make_product("Телефон", price=70000, quantity=5)
    monkeypatch.setattr("builtins.input", lambda _: "n")
    data = {
        "name": "Телефон",
        "description": "Смартфон",
        "price": 60000,
        "quantity": 3,
    }
    result = Product.new_product(data, [existing])
    assert result is existing
    assert existing.quantity == 8
    assert existing.price == 70000


def test_new_product_no_duplicate_adds_new():
    existing = make_product("Телефон")
    data = {
        "name": "Ноутбук",
        "description": "Игровой",
        "price": 100000,
        "quantity": 2,
    }
    result = Product.new_product(data, [existing])
    assert result is not existing
    assert result.name == "Ноутбук"
    assert existing.quantity == 5


# ---------------------------------------------------------------------------
# Product.__str__
# ---------------------------------------------------------------------------

def test_product_str():
    product = make_product("Телефон", price=80, quantity=15)
    assert str(product) == "Телефон, 80 руб... Остаток: 15 шт."


def test_product_str_reflects_current_price():
    product = make_product("Телефон", price=80, quantity=15)
    product.price = 100
    assert str(product) == "Телефон, 100 руб. Остаток: 15 шт."


# ---------------------------------------------------------------------------
# Product.__add__
# ---------------------------------------------------------------------------

def test_product_add():
    a = Product("A", "o", 100, 10)
    b = Product("B", "o", 200, 2)
    assert a + b == 1400


def test_product_add_is_commutative():
    a = Product("A", "o", 100, 10)
    b = Product("B", "o", 200, 2)
    assert a + b == b + a == 1400


def test_product_add_returns_int():
    a = Product("A", "o", 100, 10)
    b = Product("B", "o", 200, 2)
    assert isinstance(a + b, int)


def test_product_add_zero_quantity():
    a = Product("A", "o", 100, 0)
    b = Product("B", "o", 200, 3)
    assert a + b == 600


def test_product_add_with_itself():
    a = Product("A", "o", 100, 10)
    assert a + a == 2000


def test_smartphone_add_smartphone():
    a = make_smartphone(price=80000, quantity=3)
    b = make_smartphone(name="Samsung", price=60000, quantity=2)
    assert a + b == 80000 * 3 + 60000 * 2


def test_lawn_grass_add_lawn_grass():
    a = make_lawn_grass(price=500, quantity=100)
    b = make_lawn_grass(name="Газон 2", price=700, quantity=50)
    assert a + b == 500 * 100 + 700 * 50


@pytest.mark.parametrize(
    "make_a, make_b",
    [
        (make_smartphone, make_lawn_grass),
        (make_lawn_grass, make_smartphone),
        (make_product, make_smartphone),
        (make_smartphone, make_product),
        (make_product, make_lawn_grass),
        (make_lawn_grass, make_product),
    ],
)
def test_add_different_classes_raises(make_a, make_b):
    a = make_a()
    b = make_b()
    with pytest.raises(TypeError):
        _ = a + b


# ---------------------------------------------------------------------------
# Интеграционный сценарий
# ---------------------------------------------------------------------------

def test_full_scenario(reset_product_count):
    category = Category("Электроника")
    phone = make_smartphone(price=80000, quantity=3)
    laptop = Product("Ноутбук", "Игровой", 100000, 2)

    category.add_product(phone)
    category.add_product(laptop)

    assert Category.product_count == 2
    assert str(category) == "Электроника, количество продуктов: 5 шт."
    assert "iPhone, 80000 руб. Остаток: 3 шт." in category.products
    assert "Ноутбук, 100000 руб. Остаток: 2 шт." in category.products
    assert phone + phone == 80000 * 3 * 2
