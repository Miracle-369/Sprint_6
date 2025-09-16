import pytest
import allure
from pages.order_page import PageOrder

@pytest.mark.usefixtures('driver')
class TestOrderPage:

    @allure.title('Проверяем появления окна заказа') 
    def test_pop_up_window_order_user_1(self, driver):

        order_page = PageOrder(driver)

        order_page.click_order_button_header()

        order_page.order()

        order_page.order_rental()

        order_page.click_button_yes()

        order_page.check_window_order()

    @allure.title('Проверяем появления окна заказа') 
    def test_pop_up_window_order_user_2(self, driver):

        order_page = PageOrder(driver)

        order_page.scroll_order_button_body()

        order_page.click_order_button_body()

        order_page.order()

        order_page.order_rental()

        order_page.click_button_yes()

        order_page.check_window_order()




