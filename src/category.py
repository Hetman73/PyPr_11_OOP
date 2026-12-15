

class Category:
    name: str
    description: str
    products: list

    category_count = 0 # количество категорий
    product_count = 0 # количество товаров



    def __init__(self, name: str, description:str, products: list):

        self.name = name
        self.description = description
        self.products = products

        # Автоматическое заполнение при инициализации
        Category.category_count += 1
        Category.product_count += len(self.products)
