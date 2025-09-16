from locators import main_page_locators
from urls import Urls
from data import Users
import allure



class PageMain:

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Проверяем текст ответа первого вопроса")
    def check_drop_down_list_text_first_question(self):
        actual_text = self.driver.find_element(*main_page_locators.TEXT_FIRS_QUESTION).text
        expected_text =  Users.faq_data[0]
        assert actual_text == expected_text   

    @allure.step("Кликаем по первому вопросу")
    def click_button_first_question_list(self):
        self.driver.find_element(*main_page_locators.FIRST_QUESTION_LIST).click()

    @allure.step("Прокручиваем страницу до вопросов")
    def scroll_button_list_question(self):
        element = self.driver.find_element(*main_page_locators.LIST_QUESTION)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)  
    
    @allure.step("Проверяем текст ответа второго вопроса")
    def check_drop_down_list_text_second_question(self):

        actual_text = self.driver.find_element(*main_page_locators.TEXT_SECOND_QUESTION).text
        expected_text = Users.faq_data[1] 
        assert actual_text == expected_text

    @allure.step("Кликаем по второму вопросу")
    def click_button_second_question_list(self):
        self.driver.find_element(*main_page_locators.SECOND_QUESTION_LIST).click()    

    @allure.step("Проверяем текст ответа третего вопроса")
    def check_drop_down_list_text_third_question(self):

        actual_text = self.driver.find_element(*main_page_locators.TEXT_THIRD_QUESTION).text
        expected_text = Users.faq_data[2] 
        assert actual_text == expected_text

    @allure.step("Кликаем по третьему вопросу")
    def click_button_third_question_list(self):
        self.driver.find_element(*main_page_locators.THIRD_QUESTION_LIST).click()

    @allure.step("Проверяем текст ответа четвертого вопроса")
    def check_drop_down_list_text_fourth_question(self):

        actual_text = self.driver.find_element(*main_page_locators.TEXT_FOURT_QUESTION).text
        expected_text = Users.faq_data[3] 
        assert actual_text == expected_text

    @allure.step("Кликаем по четвертому вопросу")
    def click_button_fourth_question_list(self):
        self.driver.find_element(*main_page_locators.FOURTH_QUESTION_LIST).click()  

    @allure.step("Проверяем текст ответа пятого вопроса")
    def check_drop_down_list_text_fifth_question(self):

        actual_text = self.driver.find_element(*main_page_locators.TEXT_FIFTH_QUESTION).text
        expected_text = Users.faq_data[4] 
        assert actual_text == expected_text

    @allure.step("Кликаем по пятому вопросу")
    def click_button_fifth_question_list(self):
        self.driver.find_element(*main_page_locators.FIFTH_QUESTION_LIST).click() 

    @allure.step("Проверяем текст ответа шестого вопроса")
    def check_drop_down_list_text_sixth_question(self):

        actual_text = self.driver.find_element(*main_page_locators.TEXT_SIXTH_QUESTION).text
        expected_text = Users.faq_data[5] 
        assert actual_text == expected_text

    @allure.step("Кликаем по шестому вопросу")
    def click_button_sixth_question_list(self):
        self.driver.find_element(*main_page_locators.SIXTH_QUESTION_LIST).click()  

    @allure.step("Проверяем текст ответа седьмого вопроса")
    def check_drop_down_list_text_seventh_question(self):

        actual_text = self.driver.find_element(*main_page_locators.TEXT_SEVENTH_QUESTION).text
        expected_text = Users.faq_data[6] 
        assert actual_text == expected_text

    @allure.step("Кликаем по седьмому вопросу")
    def click_button_seventh_question_list(self):
        self.driver.find_element(*main_page_locators.SEVENTH_QUESTION_LIST).click() 

    @allure.step("Проверяем текст ответа восьмого вопроса")
    def check_drop_down_list_text_eighth_question(self):

        actual_text = self.driver.find_element(*main_page_locators.TEXT_EIGHTH_QUESTION).text
        expected_text = Users.faq_data[7] 
        assert actual_text == expected_text

    @allure.step("Кликаем по восьмому вопросу")
    def click_button_eighth_question_list(self):
        self.driver.find_element(*main_page_locators.EIGHTH_QUESTION_LIST).click()  

    @allure.step("Кликаем по кнопке заказать в шапке")
    def click_button_order_header(self):

        self.driver.find_element(*main_page_locators.BUTTON_ORDER_HEADER).click()

    @allure.step("Кликаем по ссылке Самокат в лого")
    def  click_button_logo_scooter(self):

         self.driver.find_element(*main_page_locators.BUTTON_LOGO_SCOOTER).click()

    @allure.step("Проверяем URL ")
    def check_url_home_page_scooter(self):
        
        actual_url = self.driver.current_url
        expected_url = Urls.URL_MAIN_PAGES

        assert actual_url == expected_url

    @allure.step("Кликаем по ссылке Яндекс в лого")
    def click_button_logo_yndex(self):

        self.driver.find_element(*main_page_locators.BUTTON_LOGO_YNDEX).click() 
    
    @allure.step("Открываем новое окно")
    def open_window_dzen(self):
        original_window = self.driver.current_window_handle
        all_windows = self.driver.window_handles
        for window in all_windows:
            if window != original_window:
                self.driver.switch_to.window(window)
            break    

    @allure.step("Проверяем Url dzen")    
    def check_url_home_page_dzen(self):
                
        expected_url = Urls.URL_PAGE_DZEN

        assert expected_url == self.driver.current_url 

    @allure.step("Кликаем по кнопке Заказать в шапке")
    def click_button_order_header(self):

        self.driver.find_element(*main_page_locators.BUTTON_ORDER_HEADER).click()

    @allure.step("Кликаем по кнопке Заказать на странице")
    def click_button_order_body(self):  

        self.driver.find_element(*main_page_locators.BUTTON_ORDER_BODY).click()  
     

