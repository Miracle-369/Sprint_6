from locators.main_page_locators import MainPageLocator
import allure
from pages.base_page import BasePage
from locators import order_page_locators
from data import Users
from selenium.webdriver.common.keys import Keys

class PageOrder(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Кликаем по кнопке Заказать в шапке ")
    def click_order_button_header(self):
        self.click_on_element(MainPageLocator.BUTTON_ORDER_HEADER)

    @allure.step("Кликаем по кнопке Заказать на странице")
    def click_order_button_body(self):
        self.click_on_element(MainPageLocator.BUTTON_ORDER_BODY)

    @allure.step("Прокручиваем до кнопке Заказать на странице")
    def scroll_order_button_body(self):
        self.scroll_on_element(MainPageLocator.BUTTON_ORDER_BODY) 
    
    @allure.step("Заполни первую форму")
    def set_order(self, user):
        
        self.send_keys_input(order_page_locators.INPUT_NAME, user['name'])
        self.send_keys_input(order_page_locators.INPUT_SURNAME, user['surname'])
        self.send_keys_input(order_page_locators.INPUT_ADRESS, user['address'])
        self.click_on_element(order_page_locators.INPUT_METRO)
        self.send_keys_input(order_page_locators.INPUT_METRO, user['metro_station'])
        self.send_keys_input(order_page_locators.INPUT_METRO, Keys.DOWN)
        self.send_keys_input(order_page_locators.INPUT_METRO, Keys.ENTER)
        self.send_keys_input(order_page_locators.INPUT_PHONE, user['phone'])
        self.click_on_element(order_page_locators.BUTTON_NEXT)

    @allure.step("Заполни вторую форму")
    def order_rental(self, user):
       
        self.send_keys_input(order_page_locators.INPUT_DATE, user['date'])
        self.send_keys_input(order_page_locators.INPUT_DATE, Keys.ENTER)
        self.click_on_element(order_page_locators.INPUT_RENTAL_PERIOD)
        self.click_on_element(order_page_locators.DROP_DOWN_DAY)
        self.send_keys_input(order_page_locators.INPUT_DATE, Keys.ENTER)
        self.click_on_element(order_page_locators.INPUT_COLOR_SCOORE_BLACK) 
        self.click_on_element(order_page_locators.BUTTON_ORDER)  

    @allure.step("Кликаем по кнопке Да")
    def click_button_yes(self):

        self.click_on_element(order_page_locators.BUTTON_YES)

    @allure.step('Проверить сообщение об успешном заказе')
    def check_success_message(self):
        return self.is_element_present(order_page_locators.SUCCESS_MESSAGE)
        
        
     
