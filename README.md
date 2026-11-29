# Product Category Project

Реализованы классы `Product` и `Category`.

- `Product` хранит название, описание, цену и количество.
- `Category` хранит название, описание и список товаров.
- В `Category` добавлены атрибуты класса `category_count` и `product_count`,
  которые автоматически увеличиваются при создании новых категорий и товаров.
- приватные атрибуты Product.__price и Category.__products;
- Category.add_product() и класс-атрибут Category.product_count;
- геттер Category.products;
- геттер и сеттер Product.price (с подтверждением понижения);
- класс-метод Product.new_product() с объединением дубликатов;
- Product.__str__, Category.__str__;
- Product.__add__ — полная стоимость двух товаров на складе.

## Функциональность

### Наследники Product

- **`Smartphone`** — смартфон. Дополнительные атрибуты:
  `efficiency` (производительность), `model` (модель),
  `memory` (объём встроенной памяти), `color` (цвет).
- **`LawnGrass`** — трава газонная. Дополнительные атрибуты:
  `country` (страна-производитель), `germination_period` (срок прорастания),
  `color` (цвет).

### Ограничения

- `Product.__add__` разрешает сложение только объектов **одного класса**.
  При попытке сложить `Smartphone + LawnGrass`, `Product + Smartphone`
  и т.п. выбрасывается `TypeError`.
- `Category.add_product()` принимает только объекты `Product`
  и его наследников (проверка через `isinstance`). Иначе — `TypeError`.

## Архитектура

- **`BaseProduct`** — абстрактный базовый класс (`ABC`). Описывает общую
  для всех продуктов функциональность: атрибуты `name`, `description`,
  `price` (через `_price` + property), `quantity`; абстрактные методы
  `__str__` и `__add__`.
- **`ReprMixin`** — миксин, который при создании объекта печатает в консоль
  его класс и параметры в формате
  `Product('Название', 'Описание', 1200, 10)`.
- **`Product(ReprMixin, BaseProduct)`** — конкретный продукт; реализует
  `__str__`, `__add__` (с проверкой `type()` — только товары одного класса)
  и класс-метод `new_product` (с объединением дубликатов).
- **`Smartphone(Product)`** и **`LawnGrass(Product)`** — наследники только
  от `Product`; добавляют собственные атрибуты.
- **`Category`** — категория с приватным `__products`; `add_product`
  принимает только `Product` и его наследников (`isinstance`).