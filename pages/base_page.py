import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException


class BasePage:
    
    def __init__(self, driver):
        self.driver = driver

      
    @allure.step('Подождать загрузки элемента')
    def wait_for_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_all_elements_located(*locator))

    @allure.step("Прокручиваем страницу до вопросов {locator}")
    def scroll_on_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)  

    @allure.step('Клик по элементу {locator}')
    def click_on_element(self, locator):
        element = self.driver.find_element(*locator)  
        element.click()      

    @allure.step("Получить текст элемента")
    def get_text_on_element(self, locator):
        element = self.driver.find_element(*locator)
        return element.text
    
    @allure.step("Проверяем URL ")
    def check_url(self):
        actual_Url = self.driver.current_url
        return actual_Url
    
    @allure.step("Открываем новое окно")
    def open_window(self):
        original_window = self.driver.current_window_handle
        all_windows = self.driver.window_handles
        for window in all_windows:
            if window != original_window:
                self.driver.switch_to.window(window)
            break    

    @allure.step('Заполняем поле')
    def send_keys_input(self, locator,keys):
        element = self.driver.find_element(*locator)
        element.send_keys(keys)

    @allure.step('Проверка наличия элемента {locator}')
    def is_element_present(self, locator):
        try:
            self.driver.find_element(*locator)
            return True
        except TimeoutException:
            return False    


        
    
       