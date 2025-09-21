import allure
from locators.main_page_locators import MainPageLocator
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from urls import Urls




class PageMain(BasePage):
 

    @allure.step("Прокручиваем страницу до вопросов")
    def scroll_for_list_question(self):
        self.scroll_on_element(MainPageLocator.LIST_QUESTION) 

    @allure.step('Кликаем по вопросу')
    def click_question(self, faq_number):
        faq_locator = MainPageLocator.faq_number(faq_number)
        self.click_on_element(faq_locator)
          

    @allure.step('Получить текст ответа для вопроса с индексом ')
    def check_answer_text(self,answer_number):
        self.answer_locator = MainPageLocator.answer_number(answer_number)
        return self.get_text_on_element(self.answer_locator)
            

    @allure.step('нажми на кнопку заказать')
    def click_button_order_header(self):
        self.click_on_element(MainPageLocator.BUTTON_ORDER_HEADER)

    @allure.step('Нажми на кнопку логотипа самокат')    
    def click_button_scooter(self):
        self.click_on_element(MainPageLocator.BUTTON_LOGO_SCOOTER)

    @allure.step("Проверь URL ")  
    def check_url_home_page_scooter(self):
        actual_url = self.check_url()
        expetion_result = Urls.URL_MAIN_PAGES
        return actual_url == expetion_result
    
    @allure.step('Кликни по логотипу Яндекс')
    def click_logo_yandex(self):
        self.click_on_element(MainPageLocator.BUTTON_LOGO_YNDEX)

    @allure.step('открываем окно dzen')
    def open_window_dzen(self):
        self.open_window()
  
    @allure.step("Проверь URL ")  
    def check_url_page_yandex(self):
        actual_url = self.check_url()
        expetion_result = Urls.URL_PAGE_DZEN
        return actual_url == expetion_result
    

