

from src.utils import read_json
from src.product import Product
from src.category import Category
from src.utils import read_products_from_json


def test_read_json_success_real_file():
    """Тест на реальном файле ../data/products.json."""
    result = read_json("../data/products.json")

    assert isinstance(result, list)
    assert len(result) > 0
    # Проверяем, что каждый элемент — словарь
    assert all(isinstance(item, dict) for item in result)





def test_read_products_from_json_success():
    """Тест успешного преобразования списка словарей в список Category."""
    # Входные данные — список словарей категорий
    data = [
        {
            "name": "Смартфоны",
            "description": "Мобильные телефоны",
            "products": [
                {
                    "name": "iPhone 15",
                    "description": "Флагман Apple",
                    "price": 99999.0,
                    "quantity": 5,
                },
                {
                    "name": "Samsung S24",
                    "description": "Флагман Samsung",
                    "price": 89999.0,
                    "quantity": 3,
                },
            ],
        },
        {
            "name": "Ноутбуки",
            "description": "Портативные компьютеры",
            "products": [
                {
                    "name": "MacBook Air",
                    "description": "Лёгкий ноутбук",
                    "price": 119999.0,
                    "quantity": 2,
                },
            ],
        },
    ]

    result = read_products_from_json(data)

    # 1. Результат — список
    assert isinstance(result, list)
    # 2. Количество категорий совпадает
    assert len(result) == 2
    # 3. Каждый элемент — объект Category
    assert all(isinstance(cat, Category) for cat in result)
    # 4. Названия категорий на месте
    assert result[0].name == "Смартфоны"
    assert result[1].name == "Ноутбуки"
    # 5. Товары внутри — объекты Product
    assert all(isinstance(p, Product) for p in result[0].products)
    assert len(result[0].products) == 2
    assert len(result[1].products) == 1












