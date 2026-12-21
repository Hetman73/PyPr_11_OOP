

class Category:
    name: str
    description: str
    products: list

    category_count = 0 # количество категорий
    product_count = 0 # количество товаров



    def __init__(self, name: str, description:str, products: list):

        self.name = name
        self.description = description
        self.__products = products

        # Автоматическое заполнение при инициализации
        Category.category_count += 1
        Category.product_count += len(self.products)

    def add_product(self, product):
        """Добавляет объект класса Product в приватный список товаров."""
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self):
        """Возвращает список товаров в виде строк."""
        result = ""
        for product in self.__products:
            result += f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.\n"
        return result



