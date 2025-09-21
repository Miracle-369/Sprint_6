
from pages.main_page import PageMain
from data import Users
import allure
import pytest






class TestMainPage:
    
    @allure.title('Проверяем текст ответа в первом вопросе') 
    @pytest.mark.parametrize('q_number,a_number, expected_answer', Users.faq_data)
    def test_first_question_text(self, driver, q_number,a_number, expected_answer):

        self.main_page = PageMain(driver)
        
        self.main_page.scroll_for_list_question()
        self.main_page.click_question(q_number)

        assert self.main_page.check_answer_text(a_number) == expected_answer

    @allure.step('Проверяем кнопку логотипа Самокат')   
    def test_button_logo_scooter(self,driver):
        
        main_page = PageMain(driver) 

        main_page.click_button_order_header()

        main_page.click_button_scooter()

        assert main_page.check_url_home_page_scooter()
        
    @allure.step('Проверяем логотип Яндекс') 
    def test_logo_yandex(self, driver):
        
        self.main_page = PageMain(driver)

        self.main_page.click_logo_yandex()

        self.main_page.open_window_dzen()

        self.main_page.check_url_page_yandex()
         
 
       

        
        
        
        
        