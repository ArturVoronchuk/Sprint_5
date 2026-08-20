from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from locators import *
from tests.urls import QA_DESC_EDUCATION_URL

class TestCreatingAdByAnUnauthorizedUser:
    def test_creating_ad_by_an_unauthorized_user(self, driver):

        driver.get(QA_DESC_EDUCATION_URL)
        wait = WebDriverWait(driver, 20)

        post_ads_button = wait.until(ec.element_to_be_clickable(POST_ADS_BUTTON))
        post_ads_button.click()

        #Проверить: отображается модальное окно с заголовком «Чтобы разместить объявление, авторизуйтесь».
        modal_header = wait.until(ec.visibility_of_element_located(LOGIN_REQUIRED_MODAL_TITLE))
        assert "Чтобы разместить объявление, авторизуйтесь" in modal_header.text, \
            f"Ожидалось 'Чтобы разместить объявление, авторизуйтесь.', но было: '{modal_header .text}'"