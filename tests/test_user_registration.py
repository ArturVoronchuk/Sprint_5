from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait

from data import *
from locators import *
import random
from tests.urls import *

class TestUserRegistration:
    def test_successful_registration(self, driver):

        driver.get(QA_DESC_EDUCATION_URL)
        wait = WebDriverWait(driver, 10)

        #Кликаем по кноппке "Вход и регистрация"
        button_register = wait.until(ec.element_to_be_clickable(BUTTON_LOGIN_REGISTER))
        button_register.click()

        #Кликаем по кнопке "Нет аккаунта"
        button_no_account = wait.until(ec.element_to_be_clickable(BUTTON_NO_ACCOUNT))
        button_no_account.click()

        unique_id = random.randint(10000, 99999)
        email = f"voronchuk_37_test{unique_id}@gmail.com"

        #Проверка существования поля для ввода email,заполнение поля
        email_field = wait.until(ec.element_to_be_clickable(FIELD_EMAIL))
        email_field.clear()
        email_field.send_keys(email)

        #Проверка существования поля для ввода пароля,ввод пароля
        password_field = wait.until(ec.element_to_be_clickable(FIELD_PASSWORD))
        password_field.clear()
        password_field.send_keys(PASSWORD)

        #Проверка существования поля для подтверждения пароля, подтверждение пароля
        submit_password_field = wait.until(ec.element_to_be_clickable(FIELD_SUBMIT_PASSWORD))
        submit_password_field.clear()
        submit_password_field.send_keys(PASSWORD)

        create_account_button = wait.until(ec.element_to_be_clickable(BUTTON_CREATE_ACCOUNT))
        create_account_button.click()

        #Проверяем, что произошёл переход на главную страницу
        wait.until(ec.visibility_of_element_located(AVATAR))
        user_profile_name = wait.until(ec.visibility_of_element_located(USER_DISPLAY_NAME))
        assert "User" in user_profile_name.text, f"Ожидалось 'User.', но было: '{user_profile_name.text}'"
