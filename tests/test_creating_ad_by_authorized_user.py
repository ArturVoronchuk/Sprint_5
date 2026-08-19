import time

from selenium import webdriver
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from locators import *
import random

def test_successful_creating_of_ad_bu_registered_user():
    email = "voronchuk_37_test004@gmail.com"
    password = "SomeStrongPassword"

    driver = webdriver.Chrome()
    driver.get("https://qa-desk.education-services.ru/")
    wait = WebDriverWait(driver, 30)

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

    wait.until(ec.invisibility_of_element_located(LOGIN_BUTTON))

    post_ads_button = wait.until(ec.element_to_be_clickable(POST_ADS_BUTTON))
    post_ads_button.click()

    #Заполнить все поля формы: «Название», «Описание товара», «Стоимость» — стоимость должна быть указана в числовом формате.
    unique_id = random.randint(10000, 99999)
    driver.find_element(By.XPATH, "//input[@placeholder='Название']").send_keys(f"Очень ценная вещь № {unique_id}")
    driver.find_element(By.XPATH, "//textarea[@placeholder='Описание товара']").send_keys("Очень нужная, незаменимая в быту вещь!")
    driver.find_element(By.XPATH, "//input[@placeholder='Стоимость']").send_keys("1000")

    #Выбрать из Dropdown «Категорию»
    wait.until(ec.element_to_be_clickable(DROPDOWN_PRODUCT_CATEGORY)).click()
    wait.until(ec.element_to_be_clickable(CHOICE_OF_PRODUCT)).click()

    #Выбрать из Dropdown «Город».
    wait.until(ec.element_to_be_clickable(DROPDOWN_CITY_CATEGORY)).click()
    wait.until(ec.element_to_be_clickable(CHOICE_OF_CITY)).click()

    #Выбрать RabioButton «Состояние товара».
    wait.until(ec.element_to_be_clickable(RADIOBUTTON_BU)).click()

    #Нажать кнопку «Опубликовать».
    wait.until(ec.element_to_be_clickable(PUBLISH_BUTTON)).click()

    #Перейти в профиль позьзователя
    driver.get("https://qa-desk.education-services.ru/profile")

    #Пролистываем весь список объявлений
    wait.until(ec.visibility_of_element_located((By.CSS_SELECTOR, ".pagination_shell__c6Llq")))
    while True:
        next_btn = driver.find_element(*NEXT_PAGE_BUTTON)
        if next_btn.get_attribute("disabled") is not None:
            break
        next_btn.click()
        #driver.execute_script("arguments[0].click();", next_btn)
        wait.until(ec.visibility_of_element_located((By.CSS_SELECTOR, ".pagination_shell__c6Llq")))
        time.sleep(0.5)

    # Проверить: в блоке «Мои объявления» отображается созданное объявление.
    all_cards = driver.find_elements(*CREATED_PRODUCT_CHECK)
    last_card = all_cards[-1]
    my_card = last_card.text

    assert f"Очень ценная вещь № {unique_id}" in my_card
    assert "Казань" in my_card
    assert "1 000" in my_card

    driver.quit()