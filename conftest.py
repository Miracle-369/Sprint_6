import pytest
import allure
from selenium import webdriver
from urls import Urls


@pytest.fixture(scope='function')
#@allure.step('Открываем браузер, открываем страницу , Закрываем браузер')
def driver():
    driver = webdriver.Firefox()
    driver.get(Urls.URL_MAIN_PAGES)
    yield driver
    driver.quit()