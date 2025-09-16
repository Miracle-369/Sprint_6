import pytest
import allure
from pages.main_page import PageMain



@pytest.mark.usefixtures('driver')
class TestMainPage:
    
    @allure.title('Проверяем текст ответа в первом вопросе')  
    def test_first_question_text(self,driver):

        main_page = PageMain(driver)
        
        main_page.scroll_button_list_question()
       
        main_page.click_button_first_question_list()
        
        main_page.check_drop_down_list_text_first_question() 

    @allure.title('Проверяем текст ответа в втором вопросе') 
    def test_second_question_text(self, driver):

        main_page = PageMain(driver)

        main_page.scroll_button_list_question()

        main_page.click_button_second_question_list()

        main_page.check_drop_down_list_text_second_question() 

    @allure.title('Проверяем текст ответа в третем вопросе') 
    def test_third_question_text(self,driver):
       
        main_page = PageMain(driver)
       
        main_page.scroll_button_list_question()

        main_page.click_button_third_question_list()

        main_page.check_drop_down_list_text_third_question() 

    @allure.title('Проверяем текст ответа в четвертом вопросе') 
    def test_fourth_question_text(self,driver): 
        
        main_page = PageMain(driver)
        
        main_page.scroll_button_list_question()

        main_page.click_button_fourth_question_list()

        main_page.check_drop_down_list_text_fourth_question()   

    @allure.title('Проверяем текст ответа в пятом вопросе') 
    def test_fifth_question_text(self, driver): 

        main_page = PageMain(driver)

        main_page.scroll_button_list_question()

        main_page.click_button_fifth_question_list()

        main_page.check_drop_down_list_text_fifth_question()  

    @allure.title('Проверяем текст ответа в шестом вопросе') 
    def test_sixth_question_text(self, driver): 

        main_page = PageMain(driver)

        main_page.scroll_button_list_question()

        main_page.click_button_sixth_question_list()

        main_page.check_drop_down_list_text_sixth_question()

    @allure.title('Проверяем текст ответа в седьмом вопросе') 
    def test_seventh_question_text(self, driver): 

        main_page = PageMain(driver)

        main_page.scroll_button_list_question()

        main_page.click_button_seventh_question_list()

        main_page.check_drop_down_list_text_seventh_question()

    @allure.title('Проверяем текст ответа в восьмом вопросе') 
    def test_eighth_question_text(self, driver): 

        main_page = PageMain(driver)

        main_page.scroll_button_list_question()

        main_page.click_button_eighth_question_list()

        main_page.check_drop_down_list_text_eighth_question()   

    @allure.title('Проверяем логотип Самокат') 
    def test_button_logo_scooter(self, driver):

        main_page = PageMain(driver)

        main_page.click_button_order_header()

        main_page.click_button_logo_scooter()                         

        main_page.check_url_home_page_scooter()

    @allure.title('Проверяем логотип Яндекс') 
    def test_button_logo_yndex(self, driver):

        main_page = PageMain(driver)

        main_page.click_button_logo_yndex()

        main_page.open_window_dzen()

        main_page.check_url_home_page_dzen()  
 
       

        
        
        
        
        