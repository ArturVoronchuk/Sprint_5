from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from locators import *
from tests.urls import *
from data import *

class TestOfSuccessfulLogout:
    def test_successful_logout_user(self, driver):

        driver.get(QA_DESC_EDUCATION_URL)
        wait = WebDriverWait(driver, 10)

        button_register = wait.until(ec.element_to_be_clickable(BUTTON_LOGIN_REGISTER))
        button_register.click()

        email_field = wait.until(ec.element_to_be_clickable(FIELD_EMAIL))
        email_field.clear()
        email_field.send_keys(VALID_EMAIL)

        password_field = wait.until(ec.element_to_be_clickable(FIELD_PASSWORD))
        password_field.clear()
        password_field.send_keys(PASSWORD)

        login_button = wait.until(ec.element_to_be_clickable(LOGIN_BUTTON))
        login_button.click()

        login_button = wait.until(ec.element_to_be_clickable(LOGOUT_BUTTON))
        login_button.click()

        #аватар пользователя и имя User больше не отображается в правом верхнем углу около кнопки «Разместить объявление»,
        # там теперь отображается кнопка «Вход и регистрация».
        wait.until(ec.invisibility_of_element_located(AVATAR))
        wait.until(ec.invisibility_of_element_located(USER_DISPLAY_NAME))
        wait.until(ec.element_to_be_clickable(BUTTON_LOGIN_REGISTER))

        avatar_is_invisible = not driver.find_elements(*AVATAR)
        assert avatar_is_invisible, "Аватар всё ещё отображается!"
