import json
import os
from src.product import Product
from src.category import Category


def read_json(path: str) -> list:
    """Функция считывает json файл (../data/products.json)
     и преобразует данные в список словарей"""
    full_path = os.path.join(os.path.dirname(__file__), path)
    with open(full_path, 'r', encoding="UTF-8") as file:
        data = json.load(file)
    return data


def read_products_from_json(data: list) -> list:
    """Функция принимает данные (список словарей категорий)
    и возвращает список объектов Category, внутри которых объекты Product."""
    categories = []

    for cat_data in data:
        # 1. Проходим по списку товаров внутри категории и создаём объекты Product
        products = []
        for prod in cat_data.get('products', []):
            product = Product(
                prod['name'],
                prod['description'],
                prod['price'],
                prod['quantity']
            )
            products.append(product)

        # 2. Создаём категорию с уже готовым списком товаров
        category = Category(
            cat_data['name'],
            cat_data['description'],
            products
        )
        categories.append(category)

    return categories


if __name__ == '__main__':
    data_json = read_json('../data/products.json')
    categories = read_products_from_json(data_json)
    print(categories)

    for category in categories:
        print(f"Категория: {category.name}")
        for product in category.products:
            print(f"  - {product.name}: {product.price} руб. ({product.quantity} шт.)")




