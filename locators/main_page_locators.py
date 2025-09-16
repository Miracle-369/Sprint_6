from selenium.webdriver.common.by import By



LIST_QUESTION = (By.CLASS_NAME, "accordion")

FIRST_QUESTION_LIST = (By.ID, "accordion__heading-0")
TEXT_FIRS_QUESTION = (By.XPATH, "//div[@id = 'accordion__panel-0']")

SECOND_QUESTION_LIST = (By.ID, 'accordion__heading-1')
TEXT_SECOND_QUESTION = (By.ID, 'accordion__panel-1')

THIRD_QUESTION_LIST = (By.ID, 'accordion__heading-2')
TEXT_THIRD_QUESTION = (By.ID, 'accordion__panel-2')

FOURTH_QUESTION_LIST = (By.ID, 'accordion__heading-3')
TEXT_FOURT_QUESTION =  (By.ID, 'accordion__panel-3')

FIFTH_QUESTION_LIST = (By.ID, 'accordion__heading-4')
TEXT_FIFTH_QUESTION = (By.ID, 'accordion__panel-4')

SIXTH_QUESTION_LIST = (By.ID, 'accordion__heading-5')
TEXT_SIXTH_QUESTION = (By.ID, 'accordion__panel-5')

SEVENTH_QUESTION_LIST = (By.ID, 'accordion__heading-6')
TEXT_SEVENTH_QUESTION = (By.ID, 'accordion__panel-6')

EIGHTH_QUESTION_LIST = (By.ID, 'accordion__heading-7')
TEXT_EIGHTH_QUESTION = (By.ID, 'accordion__panel-7')

BUTTON_ORDER_HEADER = (By.CSS_SELECTOR, '.Header_Nav__AGCXC > button:nth-child(1)')
BUTTON_ORDER_BODY = (By.CLASS_NAME, 'Button_Button__ra12g')

BUTTON_LOGO_SCOOTER = (By.CLASS_NAME, 'Header_LogoScooter__3lsAR')
BUTTON_LOGO_YNDEX = (By.CLASS_NAME, 'Header_LogoYandex__3TSOI')
