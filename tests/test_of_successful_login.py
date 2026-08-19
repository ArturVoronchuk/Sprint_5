from selenium import webdriver
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from locators import *

def test_successful_login_user():
    email = "voronchuk_37_test004@gmail.com"
    password = "SomeStrongPassword"

    driver = webdriver.Chrome()
    driver.get("https://qa-desk.education-services.ru/")
    wait = WebDriverWait(driver, 10)

    button_register = wait.until(ec.element_to_be_clickable(BUTTON_LOGIN_REGISTER))
    button_register.click()

    email_field = wait.until(ec.element_to_be_clickable(FIELD_EMAIL))
    email_field.clear()
    email_field.send_keys(email)

    password_field = wait.until(ec.element_to_be_clickable(FIELD_PASSWORD))
    password_field.clear()
    password_field.send_keys(password)

    login_button = wait.until(ec.element_to_be_clickable(LOGIN_BUTTON))
    login_button.click()

    #Проверить: произошёл переход на главную страницу, в правом верхнем углу около кнопки «Разместить объявление»
    # отображается аватар пользователя и имя User.
    wait.until(ec.visibility_of_element_located(AVATAR))
    user_profile_name = wait.until(ec.visibility_of_element_located(USER_DISPLAY_NAME))
    assert "User" in user_profile_name.text, f"Ожидалось 'User.', но было: '{user_profile_name.text}'"

    driver.quit()