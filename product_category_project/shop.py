"""
Модуль магазина: BaseProduct, миксин, Product, Smartphone,
LawnGrass и Category с подсчётом средней цены.

Исключения:
- ValueError при создании товара с quantity <= 0;
- ZeroDivisionError перехватывается в Category.average_price().
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class CreationLoggerMixin:
    """Миксин: печатает в консоль информацию о создании объекта."""

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        print(f"Создан объект класса {self.__class__.__name__}")


class BaseProduct(CreationLoggerMixin, ABC):
    """Абстрактный базовый класс товара"""

    def __init__(
        self,
        name: str,
        description: str,
        price: int,
        quantity: int,
    ) -> None:
        if quantity <= 0:
            raise ValueError(
                "Товар с нулевым количеством не может быть добавлен"
            )
        super().__init__()  # ← запускает логирование из миксина
        self.name: str = name
        self.description: str = description
        self._price: int = price
        self.quantity: int = quantity

    @property
    def price(self) -> int:
        return self._price

    @price.setter
    def price(self, new_price: int) -> None:
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return
        if new_price < self._price:
            answer = input("Понизить цену? y/n: ")
            if answer.lower() != "y":
                return
        self._price = new_price

    @abstractmethod
    def __str__(self) -> str:
        ...

    @abstractmethod
    def __add__(self, other: BaseProduct) -> int:
        ...


class Product(BaseProduct):
    """Универсальный товар"""

    @classmethod
    def new_product(
        cls,
        product_data: dict,
        products: list[BaseProduct] | None = None,
    ) -> Product:
        name = product_data["name"]
        description = product_data["description"]
        price = product_data["price"]
        quantity = product_data["quantity"]

        if products is not None:
            for product in products:
                if product.name == name:
                    product.quantity += quantity
                    if price > product.price:
                        product.price = price
                    return product  # type: ignore[return-value]

        return cls(name, description, price, quantity)

    def __str__(self) -> str:
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: BaseProduct) -> int:
        return self.price * self.quantity + other.price * other.quantity


class Smartphone(Product):
    """Смартфон"""

    def __init__(
        self,
        name: str,
        description: str,
        price: int,
        quantity: int,
        efficiency: float,
        model: str,
        memory: int,
        color: str,
    ) -> None:
        super().__init__(name, description, price, quantity)
        self.efficiency: float = efficiency
        self.model: str = model
        self.memory: int = memory
        self.color: str = color

    def __str__(self) -> str:
        return (
            f"{self.name} ({self.model}, {self.color}, {self.memory} ГБ), "
            f"{self.price} руб. Остаток: {self.quantity} шт."
        )


class LawnGrass(Product):
    """Газонная трава"""

    def __init__(
        self,
        name: str,
        description: str,
        price: int,
        quantity: int,
        country: str,
        germination_period: str,
        color: str,
    ) -> None:
        super().__init__(name, description, price, quantity)
        self.country: str = country
        self.germination_period: str = germination_period
        self.color: str = color

    def __str__(self) -> str:
        return (
            f"{self.name} ({self.country}, {self.color}, "
            f"срок всхожести: {self.germination_period}), "
            f"{self.price} руб. Остаток: {self.quantity} шт."
        )


class Category:
    """Категория товаров."""

    product_count: int = 0

    def __init__(self, name: str) -> None:
        self.name: str = name
        self.__products: list[BaseProduct] = []

    def add_product(self, product: BaseProduct) -> None:
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        return "".join(f"{product}\n" for product in self.__products)

    def average_price(self) -> float:
        """Средняя цена товаров категории. Пустая категория → 0.."""
        try:
            return sum(product.price for product in self.__products) / len(
                self.__products
            )
        except ZeroDivisionError:
            return 0

    def __str__(self) -> str:
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."
