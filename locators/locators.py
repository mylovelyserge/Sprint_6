from selenium.webdriver.common.by import By

# Header
LOGO_SCOOTER = (By.CSS_SELECTOR, "a.Header_LogoScooter__3lsAR")
LOGO_YANDEX = (By.CSS_SELECTOR, "a.Header_LogoYandex__3TSOI")
ORDER_BUTTON_HEADER = (By.XPATH, "//div[contains(@class,'Header_Header')]//button[text()='Заказать']")
COOKIE_BUTTON = (By.CSS_SELECTOR, "button.App_CookieButton__3cvqF")

# Main page — нижняя кнопка "Заказать"
ORDER_BUTTON_BOTTOM = (By.CSS_SELECTOR, "div.Home_FinishButton__1_cWm button")

# FAQ (react-accessible-accordion)
FAQ_SECTION = (By.CSS_SELECTOR, "div.Home_FAQ__3uVm4")


def FAQ_BUTTON(question_text):
    return (By.XPATH, f"//div[@class='accordion__button' and text()='{question_text}']")


def FAQ_PANEL(question_text):
    return (By.XPATH,
            f"//div[@class='accordion__item']"
            f"[.//div[@class='accordion__button' and text()='{question_text}']]"
            f"//div[@class='accordion__panel']")


# Форма заказа — шаг 1
FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Имя']")
LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Фамилия']")
ADDRESS_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Адрес: куда привезти заказ']")
METRO_INPUT = (By.CSS_SELECTOR, "input.select-search__input")
METRO_OPTION = (By.CSS_SELECTOR, "li.select-search__row")
PHONE_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Телефон: на него позвонит курьер']")
NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

# Форма заказа — шаг 2
DATE_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Когда привезти самокат']")
DATE_NEXT_MONTH_BTN = (By.CSS_SELECTOR, ".react-datepicker__navigation--next")
DATE_FIRST_AVAILABLE = (By.CSS_SELECTOR,
                        ".react-datepicker__day"
                        ":not(.react-datepicker__day--disabled)"
                        ":not(.react-datepicker__day--outside-month)")
RENTAL_DROPDOWN = (By.CSS_SELECTOR, "div.Dropdown-control")


def RENTAL_OPTION(rental_text):
    return (By.XPATH, f"//div[contains(@class,'Dropdown-option') and text()='{rental_text}']")


COLOR_BLACK = (By.CSS_SELECTOR, "label[for='black']")
COLOR_GREY = (By.CSS_SELECTOR, "label[for='grey']")
COMMENT_INPUT = (By.CSS_SELECTOR, "input[placeholder='Комментарий для курьера']")
ORDER_SUBMIT_BUTTON = (By.XPATH, "//div[contains(@class,'Order_Buttons')]//button[text()='Заказать']")

# Модальное окно подтверждения
CONFIRM_MODAL = (By.CSS_SELECTOR, "div.Order_Modal__YZ-d3")
CONFIRM_YES = (By.XPATH, "//div[contains(@class,'Order_Modal')]//button[text()='Да']")
CONFIRM_NO = (By.XPATH, "//div[contains(@class,'Order_Modal')]//button[text()='Нет']")

# Модальное окно успеха
SUCCESS_HEADER = (By.XPATH, "//div[contains(@class,'Order_Modal')]//*[contains(text(),'Заказ оформлен')]")
SUCCESS_VIEW_STATUS = (By.XPATH, "//div[contains(@class,'Order_Modal')]//button[contains(text(),'Посмотреть статус')]")
