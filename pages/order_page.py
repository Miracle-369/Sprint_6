from locators import main_page_locators
import allure
from locators import order_page_locators
from data import Users
from selenium.webdriver.common.keys import Keys

class PageOrder:

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Кликаем по кнопке Заказать в шапке ")
    def click_order_button_header(self):
        self.driver.find_element(*main_page_locators.BUTTON_ORDER_HEADER).click()

    @allure.step("Кликаем по кнопке Заказать на странице")
    def click_order_button_body(self):
        self.driver.find_element(*main_page_locators.BUTTON_ORDER_BODY).click() 

    @allure.step("Прокручиваем до кнопке Заказать на странице")
    def scroll_order_button_body(self):

        element = self.driver.find_element(*main_page_locators.BUTTON_ORDER_BODY)
        self.driver.execute_script("arguments[0].scrollIntoView();", element) 

    @allure.step("Заполняем поле Имя")
    def we_fill_in_field_name(self):

        self.driver.find_element(*order_page_locators.INPUT_NAME).send_keys(*Users.user_1[0])

    @allure.step("Заполняем поле Фамилия")
    def we_fill_in_field_surname(self):

        self.driver.find_element(*order_page_locators.INPUT_SURNAME).send_keys(*Users.user_1[1])

    @allure.step("Заполняем поле Адрес")
    def we_fill_in_field_adress(self):

        self.driver.find_element(*order_page_locators.INPUT_ADRESS).send_keys(*Users.user_1[2])

    @allure.step("Кликаем по полю Метро")
    def click_input_metro_station(self):

        self.driver.find_element(*order_page_locators.INPUT_METRO).click()

    @allure.step("Заполняем поле Метро")
    def we_fill_in_field_metro_station(self):

        self.driver.find_element(*order_page_locators.INPUT_METRO).send_keys(*Users.user_1[3]) 

    @allure.step("Заполняем поле Телефон")
    def we_fill_in_field_number(self):

      self.driver.find_element(*order_page_locators.INPUT_PHONE).send_keys(*Users.user_1[4]) 

    @allure.step("Кликаем по кнопке Далее")
    def click_button_order_next(self):

        self.driver.find_element(*order_page_locators.BUTTON_NEXT).click() 

    @allure.step("Кликаем на стрелочку вниз")
    def click_button_down(self):
        
        self.driver.find_element(*order_page_locators.INPUT_METRO).send_keys(Keys.DOWN) 

    @allure.step("Кликаем на Enter")
    def click_button_enter(self):

        self.driver.find_element(*order_page_locators.INPUT_METRO).send_keys(Keys.ENTER)
    
    @allure.step("Обеденили шаги в один")
    def order(self):
        
        self.we_fill_in_field_name()
        self.we_fill_in_field_surname()
        self.we_fill_in_field_adress()
        self.click_input_metro_station()
        self.we_fill_in_field_metro_station()
        self.click_button_down()
        self.click_button_enter()
        self.we_fill_in_field_number()
        self.click_button_order_next()

    @allure.step("Заполняем поле Дата")
    def set_date(self):

        self.driver.find_element(*order_page_locators.INPUT_DATE).send_keys(*Users.user_1[5])

    @allure.step("Кликаем по Enter")
    def set_date_click_enter(self):
        self.driver.find_element(*order_page_locators.INPUT_DATE).send_keys(Keys.ENTER)  

    @allure.step("Кликаем по полю Срок аренды")
    def click_rental_period(self):

        self.driver.find_element(*order_page_locators.INPUT_RENTAL_PERIOD).click()

    @allure.step("Кликаем в выподающем списке по одни сутки ")
    def click_button_drop_down_rental_period(self):

        self.driver.find_element(*order_page_locators.DROP_DOWN_DAY).click() 

    @allure.step("Обединили в один шаг для срока аренды")
    def set_rental_period(self):

        self.click_rental_period()
        self.click_button_drop_down_rental_period()

    @allure.step("Заполняем чек бокс ")
    def set_check_boks(self):

        self.driver.find_element(*order_page_locators.INPUT_COLOR_SCOORE_BLACK).click() 
    
    @allure.step("Кликаем по кнопке Заказать")
    def click_button_order(self):

        self.driver.find_element(*order_page_locators.BUTTON_ORDER).click()

    @allure.step("Обьеденили шаги")
    def order_rental(self):

        self.set_date()
        self.set_date_click_enter()
        self.set_rental_period()
        self.set_check_boks()
        self.click_button_order()   

    @allure.step("Кликаем по кнопке Да")
    def click_button_yes(self):

        self.driver.find_element(*order_page_locators.BUTTON_YES).click() 

    @allure.step("Проверяем заголовок окна Заказа")
    def check_window_order(self):

        self.title = self.driver.find_element(*order_page_locators.WINDOW_ORDER_TITLE).text
        
        assert "Заказ оформлен" == self.title


    @allure.step("Заполняем поле Имя")
    def we_fill_in_field_name(self):

        self.driver.find_element(*order_page_locators.INPUT_NAME).send_keys(*Users.user_2[0])

    @allure.step("Заполняем поле Фамилия")
    def we_fill_in_field_surname(self):

        self.driver.find_element(*order_page_locators.INPUT_SURNAME).send_keys(*Users.user_2[1])

    @allure.step("Заполняем поле Адрес")
    def we_fill_in_field_adress(self):

        self.driver.find_element(*order_page_locators.INPUT_ADRESS).send_keys(*Users.user_2[2])

    @allure.step("Кликнули по полю Метро")
    def click_input_metro_station(self):

        self.driver.find_element(*order_page_locators.INPUT_METRO).click()

    @allure.step("Заполняем поле Метро")
    def we_fill_in_field_metro_station(self):

        self.driver.find_element(*order_page_locators.INPUT_METRO).send_keys(*Users.user_2[3]) 

    @allure.step("Заполняем поле Телефон")
    def we_fill_in_field_number(self):

      self.driver.find_element(*order_page_locators.INPUT_PHONE).send_keys(*Users.user_2[4]) 

    @allure.step("Кликнули по кнопке Далее")
    def click_button_order_next(self):

        self.driver.find_element(*order_page_locators.BUTTON_NEXT).click() 

    @allure.step("Кликнули по кнопке вниз")
    def click_button_down(self):
        
        self.driver.find_element(*order_page_locators.INPUT_METRO).send_keys(Keys.DOWN) 

    @allure.step("Кликнули по Enter")
    def click_button_enter(self):

        self.driver.find_element(*order_page_locators.INPUT_METRO).send_keys(Keys.ENTER)
    
    @allure.step("Обьединили в один шаг")
    def order(self):
        
        self.we_fill_in_field_name()
        self.we_fill_in_field_surname()
        self.we_fill_in_field_adress()
        self.click_input_metro_station()
        self.we_fill_in_field_metro_station()
        self.click_button_down()
        self.click_button_enter()
        self.we_fill_in_field_number()
        self.click_button_order_next()

    @allure.step("Заполняем поле Дата")
    def set_date(self):

        self.driver.find_element(*order_page_locators.INPUT_DATE).send_keys(*Users.user_2[5])

    @allure.step("Кликаем по Enter")
    def set_date_click_enter(self):
        self.driver.find_element(*order_page_locators.INPUT_DATE).send_keys(Keys.ENTER)  

    @allure.step("Кликаем по полю срок аренды")
    def click_rental_period(self):

        self.driver.find_element(*order_page_locators.INPUT_RENTAL_PERIOD).click()

    @allure.step("Кликаем по один день в выпадающем списке")
    def click_button_drop_down_rental_period(self):

        self.driver.find_element(*order_page_locators.DROP_DOWN_DAY).click() 

    @allure.step("Обеденили в один шаг для поля срок аренды")
    def set_rental_period(self):

        self.click_rental_period()
        self.click_button_drop_down_rental_period()

    @allure.step("Заполняем чек бокс")
    def set_check_boks(self):

        self.driver.find_element(*order_page_locators.INPUT_COLOR_SCOORE_GREY).click() 
    
    @allure.step("Кликаем по кнопке Заказать")
    def click_button_order(self):

        self.driver.find_element(*order_page_locators.BUTTON_ORDER).click()

    @allure.step("Обединили в шаги")
    def order_rental(self):

        self.set_date()
        self.set_date_click_enter()
        self.set_rental_period()
        self.set_check_boks()
        self.click_button_order()   

    @allure.step("Кликаем по кнопке Да")
    def click_button_yes(self):

        self.driver.find_element(*order_page_locators.BUTTON_YES).click() 

    @allure.step("Проверяем заголовок для окна заказа")
    def check_window_order(self):

        self.title = self.driver.find_element(*order_page_locators.WINDOW_ORDER_TITLE).text
        
        assert "Заказ оформлен" == self.title        
