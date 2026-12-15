from src.category import Category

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