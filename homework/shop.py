"""
Протестируйте классы из модуля homework/models.py
"""
import pytest


class TestProducts:
    """
    Тестовый класс - это способ группировки ваших тестов по какой-то тематике
    Например, текущий класс группирует тесты на класс Product
    """

    def test_product_check_quantity(self, product):
        # TODO напишите проверки на метод check_quantity
        assert product.check_quantity(1000) == True
        assert product.check_quantity(1001) == False
        assert product.check_quantity(999) == True
        assert product.check_quantity(0) == True


    def test_product_buy(self, product):
        # TODO напишите проверки на метод buy

        product.buy(100)
        assert product.quantity == 900

        product.buy(90)
        assert product.quantity == 810

        product.buy(0)
        assert product.quantity == 810

        product.buy(810)
        assert product.quantity == 0


    def test_product_buy_more_than_available(self, product):
        # TODO напишите проверки на метод buy,
        #  которые ожидают ошибку ValueError при попытке купить больше, чем есть в наличии
        with pytest.raises(ValueError, match="^К сожалению такого количества товара нет на складе$"):
            product.buy(1001)


class TestCart:
    """
    TODO Напишите тесты на методы класса Cart
        На каждый метод у вас должен получиться отдельный тест
        На некоторые методы у вас может быть несколько тестов.
        Например, негативные тесты, ожидающие ошибку (используйте pytest.raises, чтобы проверить это)
    """


    def test_add_product_into_cart(self, cart, product):

        cart.add_product(product,3)
        assert  cart.products[product] == 3

        cart.add_product(product,10)
        assert cart.products[product] == 13

        cart.add_product(product,0)
        assert cart.products[product] == 13


    def test_add_new_product_into_cart(self,product,cart,add_product_1,add_product_2):

        assert len(cart.products) == 2

    def test_remove_count_product(self,product,cart,add_product_1):

        cart.remove_product(product,13)
        assert cart.products[product] == 7

        cart.remove_product(product,10)
        assert product not in cart.products


    def test_remove_cart_wth_buy_count_none(self,product,cart,add_product_1):

        cart.remove_product(product,None)
        assert product not in cart.products


    def test_remove_one_product_when_multiple_in_cart(self,cart,product,product2,add_product_1,add_product_2):

        cart.remove_product(product2,5)
        assert product2 not in cart.products
        assert  len(cart.products) == 1
        assert cart.products[product] == 20


    def test_clear_all_cart(self,cart,product,add_product_1,product2,add_product_2):
        cart.clear()

        assert  product,product2 not in cart.products

    def test_get_total_price_in_cart(self,product,cart,add_product_1,add_product_2):

        #продукт 1 = цена 100 покупаем 20
        #продукт 2 = цена 500 покупаем 5

        total_price = cart.get_total_price()
        expected_total = (500 * 5) + (100 * 20)
        assert total_price == expected_total

    def test_buy_product_from_cart(self,cart,product,product2,add_product_1,add_product_2):

        #продукт 1 = покупаем 20, общее кол-во 1000
        #продукт 2 = покупаем 5, общее кол-во 10
        cart.buy()
        assert product.quantity == 980
        assert  product2.quantity == 5

    def test_cart_exceeds_max_quantity(self,cart,product2,add_max_quantity_product):

        with pytest.raises(ValueError,match='^Заданного количества товара нет на складе$'):
            cart.buy()






























