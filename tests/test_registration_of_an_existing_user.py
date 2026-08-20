from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from locators import *
from tests.urls import *
from data import *

class TestRegistrationOfAnExistingUser:
    def test_registration_already_existing_user(self, driver):

        driver.get(QA_DESC_EDUCATION_URL)
        wait = WebDriverWait(driver, 30)

        button_register = wait.until(ec.element_to_be_clickable(BUTTON_LOGIN_REGISTER))
        button_register.click()

        button_no_account = wait.until(ec.element_to_be_clickable(BUTTON_NO_ACCOUNT))
        button_no_account.click()

        email_field = wait.until(ec.element_to_be_clickable(FIELD_EMAIL))
        email_field.clear()
        email_field.send_keys(VALID_EMAIL)

        password_field = wait.until(ec.element_to_be_clickable(FIELD_PASSWORD))
        password_field.clear()
        password_field.send_keys(PASSWORD)

        submit_password_field = wait.until(ec.element_to_be_clickable(FIELD_SUBMIT_PASSWORD))
        submit_password_field.clear()
        submit_password_field.send_keys(password)

        create_account_button = wait.until(ec.element_to_be_clickable(BUTTON_CREATE_ACCOUNT))
        create_account_button.click()

        #Проверить: поля Email, «Пароль», «Повторите пароль» выделены красным,
        # под полем Email отображается сообщение «Ошибка».
        email_parent = email_field.find_element(By.XPATH, "..")
        wait.until(lambda d: "input_inputError__fLUP9" in (email_parent.get_attribute("class") or ""))
        assert "input_inputError__fLUP9" in email_parent.get_attribute("class"), "Поле Email не подсветилось красным"

        password_parent = password_field.find_element(By.XPATH, "..")
        wait.until(lambda d: "input_inputError__fLUP9" in (password_parent.get_attribute("class") or ""))
        assert "input_inputError__fLUP9" in password_parent.get_attribute("class"), "Поле Пароль не подсветилось красным"

        submit_pass_parent = submit_password_field.find_element(By.XPATH, "..")
        wait.until(lambda d: "input_inputError__fLUP9" in (submit_pass_parent.get_attribute("class") or ""))
        assert "input_inputError__fLUP9" in submit_pass_parent.get_attribute(
            "class"), "Поле Повторите пароль не подсветилось красным"

        error_message = wait.until(ec.visibility_of_element_located(ERROR_MESSAGE))
        assert error_message.text.strip() == "Ошибка", f"Ожидалось сообщение 'Ошибка', а получили: '{error_message.text}'"
