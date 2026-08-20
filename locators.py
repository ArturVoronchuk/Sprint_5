from selenium.webdriver.common.by import By

BUTTON_LOGIN_REGISTER = (By.XPATH, "//button[contains(@class, 'inButtonText') and contains(., 'Вход и регистрация')]")
BUTTON_NO_ACCOUNT = (By.XPATH, "//button[contains(@class, 'inButtonText') and contains(., 'Нет аккаунта')]")
BUTTON_CREATE_ACCOUNT = (By.XPATH, "//button[contains(@class, 'inButtonText') and contains(., 'Создать аккаунт')]")
LOGIN_BUTTON = (By.XPATH, "//button[contains(@class, 'inButtonText') and contains(., 'Войти')]")
LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выйти')]")
POST_ADS_BUTTON = (By.XPATH, "//button[text() = 'Разместить объявление']")
PUBLISH_BUTTON = (By.XPATH, "//button[contains(@class, 'inButtonText') and contains(., 'Опубликовать')]")
NEXT_PAGE_BUTTON = (By.CSS_SELECTOR, "button.arrowButton.arrowButton--right")
PROFILE_BUTTON = (By.XPATH, "//button[@class='circleSmall']")
LOGIN_REQUIRED_MODAL_TITLE = (By.XPATH, "//h1[contains(text(), 'Чтобы разместить объявление, авторизуйтесь')]")
SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='Я хочу купить...']")

FIELD_EMAIL = (By.NAME, "email")
FIELD_PASSWORD = (By.NAME, "password")
FIELD_SUBMIT_PASSWORD = (By.NAME, "submitPassword")

USER_DISPLAY_NAME = (By.CSS_SELECTOR, "h3.profileText.name")

AVATAR = (By.CSS_SELECTOR, "button.circleSmall")

ERROR_MESSAGE = (By.XPATH, "//div[.//input[@name='email']]//*[contains(text(), 'Ошибка')]")

#dropDowns
DROPDOWN_PRODUCT_CATEGORY = (By.XPATH, """
    //div[contains(@class, 'dropDownMenu_dropMenu__sBxhz')]//input[@name='category']/ancestor::
    div[contains(@class, 'dropDownMenu_input__itKtw')]//button[contains(@class, 'dropDownMenu_arrowDown')]
    """)
CHOICE_OF_PRODUCT = (By.XPATH, """
    //div[contains(@class, 'dropDownMenu_dropMenu__sBxhz')]
    //input[@name='category']
    /parent::div
    /parent::div
    //span[contains(text(), 'Технологии')]
    /parent::button
    """)
DROPDOWN_CITY_CATEGORY = (By.XPATH,"""
    //div[contains(@class, 'dropDownMenu_dropMenu__sBxhz')]//input[@name='city']/ancestor::
    div[contains(@class, 'dropDownMenu_input__itKtw')]//button[contains(@class, 'dropDownMenu_arrowDown')]
    """)
CHOICE_OF_CITY = (By.XPATH, """
    //div[contains(@class, 'dropDownMenu_dropMenu__sBxhz')]
    //input[@name='city']
    /parent::div
    /parent::div
    //span[contains(text(), 'Казань')]
    /parent::button
    """)
RADIOBUTTON_BU = (By.XPATH, "//div[@class='radioUnput_inputRegular__FbVbr']")

CREATED_PRODUCT_CHECK = (By.XPATH, "//div[contains(@class, 'card') and .//h2[contains(@class, 'h2')]]")

NAME_OF_CARD = (By.XPATH, "//input[@placeholder='Название']")
TEXT_OF_CARD = (By.XPATH, "//textarea[@placeholder='Описание товара']")
PRICE_OF_CARD = (By.XPATH, "//input[@placeholder='Стоимость']")