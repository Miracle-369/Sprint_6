import pytest
import allure


from pages.order_page import PageOrder
from data import Users






class TestOrderPage:



    @pytest.mark.parametrize('user_data', [
        Users.user_1
    ])
    @allure.title('Проверяем появления окна заказа') 
    def test_pop_up_window_order_user_1(self, driver, user_data):

        self.order_page = PageOrder(driver)

        self.order_page.click_order_button_header()

        self.order_page.set_order(user_data)

        self.order_page.order_rental(user_data)

        self.order_page.click_button_yes()

        assert self.order_page.check_success_message()

    @pytest.mark.parametrize('user_data', [
        Users.user_2
        ])
    @allure.title('Проверяем появления окна заказа') 
    def test_pop_up_window_order_user_2(self, driver, user_data):

        self.order_page = PageOrder(driver)

        self.order_page.scroll_order_button_body()

        self.order_page.click_order_button_body()

        self.order_page.set_order(user_data)

        self.order_page.order_rental(user_data)

        self.order_page.click_button_yes()

        assert self.order_page.check_success_message()    




