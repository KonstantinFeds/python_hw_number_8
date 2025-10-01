import pytest
from homework.models import Product, Cart


@pytest.fixture
def product():
    return Product("book", 100, "This is a book", 1000)

@pytest.fixture()
def cart():
    return Cart()

@pytest.fixture()
def add_product_1(cart,product):
    cart.add_product(product,20)

@pytest.fixture()
def add_product_2(cart,product2):
    cart.add_product(product2,5)

@pytest.fixture
def product2():
    return Product("Ball", 500, "sports ball", 10)

@pytest.fixture()
def add_max_quantity_product(cart,product2):
    cart.add_product(product2,11)

