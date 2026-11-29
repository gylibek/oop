"""
Модуль магазина.

Реализовано:
- абстрактный базовый класс BaseProduct;
- класс-миксин ReprMixin — печатает в консоль класс и параметры
  созданного объекта;
- класс Product (наследник ReprMixin и BaseProduct);
- классы-наследники Product: Smartphone и LawnGrass;
- класс Category с приватным списком товаров;
- вся механика предыдущих домашних заданий.
"""

from __future__ import annotations

import inspect
from abc import ABC, abstractmethod


class ReprMixin:
    """Миксин: при создании объекта печатает его класс и параметры."""

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        print(repr(self))

    def __repr__(self) -> str:
        sig = inspect.signature(type(self).__init__)
        parts: list[str] = []
        for name, param in sig.parameters.items():
            if name == "self":
                continue
            if param.kind in (
                inspect.Parameter.VAR_POSITIONAL,
                inspect.Parameter.VAR_KEYWORD,
            ):
                continue
            try:
                value = getattr(self, name)
            except AttributeError:
                continue
            parts.append(repr(value))
        return f"{type(self).__name__}({', '.join(parts)})"


class BaseProduct(ABC):
    """Абстрактный базовый класс продукта.

    Содержит общую для всех продуктов функциональность:
    атрибуты name, description, _price, quantity,
    свойство price с геттером и сеттером,
    абстрактные методы __str__ и __add__.
    """

    def __init__(
        self,
        name: str,
        description: str,
        price: int,
        quantity: int,
    ) -> None:
        self.name = name
        self.description = description
        self._price = price
        self.quantity = quantity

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
    def __add__(self, other: "BaseProduct") -> int:
        ...


class Product(ReprMixin, BaseProduct):
    """Конкретный продукт магазина..."""

    def __init__(
        self,
        name: str,
        description: str,
        price: int,
        quantity: int,
    ) -> None:
        super().__init__(name, description, price, quantity)

    @classmethod
    def new_product(
        cls,
        product_data: dict,
        products: list["Product"] | None = None,
    ) -> "Product":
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
                    return product

        return cls(name, description, price, quantity)

    def __str__(self) -> str:
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: "BaseProduct") -> int:
        if type(self) is not type(other):
            raise TypeError(
                "Складывать можно только товары одного и того же класса"
            )
        return self.price * self.quantity + other.price * other.quantity


class Smartphone(Product):
    """Смартфон — наследник Product."""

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
        # Доп. атрибуты ставим ДО super().__init__, чтобы миксин
        # напечатал полную информацию об объекте.
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color
        super().__init__(name, description, price, quantity)


class LawnGrass(Product):
    """Трава газонная — наследник Product"""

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
        self.country = country
        self.germination_period = germination_period
        self.color = color
        super().__init__(name, description, price, quantity)


class Category:
    """Категория товаров."""

    product_count: int = 0

    def __init__(self, name: str) -> None:
        self.name = name
        self.__products: list[Product] = []

    def add_product(self, product: Product) -> None:
        if not isinstance(product, Product):
            raise TypeError(
                "В категорию можно добавлять только объекты Product "
                "и его наследников"
            )
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        return "".join(f"{product}\n" for product in self.__products)

    def __str__(self) -> str:
        total_quantity = sum(p.quantity for p in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."

