

def test_product_initialization(first_product):
    """Тест корректности инициализации объектов класса Product."""
    assert first_product.name == "Samsung Galaxy S23 Ultra"
    assert first_product.description == "256GB, Серый цвет, 200MP камера"
    assert first_product.price == 180000.0
    assert first_product.quantity == 5


def test_price_getter(first_product):
    """Геттер возвращает цену товара из фикстуры."""
    assert first_product.price == 180000.0


def test_set_valid_price(first_product):
    """Положительная цена устанавливается."""
    first_product.price = 200000.0
    assert first_product.price == 200000.0

def test_set_negative_price(first_product, capsys):
    """Отрицательная цена не устанавливается, выводится сообщение."""
    first_product.price = -50
    assert first_product.price == 180000.0
    assert "Цена не должна быть нулевая или отрицательная" in capsys.readouterr().out