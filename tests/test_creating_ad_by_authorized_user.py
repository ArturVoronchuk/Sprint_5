import time

from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from locators import *
import random
from tests.urls import *
from data import *

class TestCreatingAdByAuthorizedUser:
    def test_successful_creating_of_ad_bu_registered_user(self, driver):

        driver.get(QA_DESC_EDUCATION_URL)
        wait = WebDriverWait(driver, 30)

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

        wait.until(ec.invisibility_of_element_located(LOGIN_BUTTON))

        post_ads_button = wait.until(ec.element_to_be_clickable(POST_ADS_BUTTON))
        post_ads_button.click()

        #Заполнить все поля формы: «Название», «Описание товара», «Стоимость» — стоимость должна быть указана в числовом формате.
        unique_id = random.randint(10000, 99999)
        driver.find_element(*NAME_OF_CARD).send_keys(f"Очень ценная вещь № {unique_id}")
        driver.find_element(*TEXT_OF_CARD).send_keys("Очень нужная, незаменимая в быту вещь!")
        driver.find_element(*PRICE_OF_CARD).send_keys("1000")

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
        wait.until(ec.visibility_of_element_located(SEARCH_INPUT))
        wait.until(ec.presence_of_element_located(PROFILE_BUTTON)).click()

        #Пролистываем весь список объявлений
        while True:
            wait.until(ec.visibility_of_element_located(NEXT_PAGE_BUTTON))
            next_btn = driver.find_element(*NEXT_PAGE_BUTTON)
            if next_btn.get_attribute("disabled") is not None:
                break
            first_available_card_in_dom = wait.until(ec.presence_of_element_located(CREATED_PRODUCT_CHECK))
            wait.until(ec.element_to_be_clickable(NEXT_PAGE_BUTTON)).click()
            wait.until(ec.staleness_of(first_available_card_in_dom))
            wait.until(ec.visibility_of_element_located(NEXT_PAGE_BUTTON))
            wait.until(ec.presence_of_all_elements_located(CREATED_PRODUCT_CHECK))

        # Проверить: в блоке «Мои объявления» отображается созданное объявление.
        all_cards = driver.find_elements(*CREATED_PRODUCT_CHECK)
        last_card = all_cards[-1]
        my_card = last_card.text

        assert f"Очень ценная вещь № {unique_id}" in my_card
        assert "Казань" in my_card
        assert "1 000" in my_card
