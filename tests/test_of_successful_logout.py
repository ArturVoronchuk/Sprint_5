from selenium import webdriver
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from locators import *

def test_successful_logout_user():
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

    login_button = wait.until(ec.element_to_be_clickable(LOGOUT_BUTTON))
    login_button.click()

    #аватар пользователя и имя User больше не отображается в правом верхнем углу около кнопки «Разместить объявление»,
    # там теперь отображается кнопка «Вход и регистрация».
    wait.until(ec.invisibility_of_element_located(AVATAR))
    wait.until(ec.invisibility_of_element_located(USER_DISPLAY_NAME))
    wait.until(ec.element_to_be_clickable(BUTTON_LOGIN_REGISTER))

    driver.quit()