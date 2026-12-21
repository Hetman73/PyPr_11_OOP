from src.category import Category
from src.product import Product

def test_category_initialization(first_category):
    """Тест корректности инициализации объектов класса Category."""
    assert first_category.name == "Смартфоны"
    assert first_category.description.startswith("Смартфоны, как средство")
    # Проверяем, что в списке именно 2 товара и это правильные объекты
    assert len(first_category.products) == 2
    assert first_category.products[0].name == "Samsung Galaxy S23 Ultra"
    assert first_category.products[1].name == "Iphone 15"


def test_product_count(first_category):
    """Тест подсчета количества продуктов (product_count)."""
    # После создания одной категории с 2 товарами счетчик должен быть равен 2
    assert Category.product_count == 2


def test_category_count(first_category):
    """Тест подсчета количества категорий (category_count)."""
    # После создания одной категории счетчик должен быть равен 1
    assert Category.category_count == 1


def test_add_product_increases_list(first_category, first_product):
    """add_product добавляет товар в категорию."""
    # создаём новый товар, чтобы не дублировать
    new_product = Product("Xiaomi", "Флагман", 90000.0, 3)
    first_category.add_product(new_product)
    assert new_product.name in first_category.products

def test_add_product_increases_product_count(first_category):
    """add_product увеличивает счётчик product_count на 1."""
    before = Category.product_count
    first_category.add_product(Product("Xiaomi", "Флагман", 90000.0, 3))
    assert Category.product_count == before + 1


def test_products_property_returns_string(first_category):
    """Свойство products возвращает строку."""
    assert isinstance(first_category.products, str)


