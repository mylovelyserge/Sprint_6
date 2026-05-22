import time

from pages.base_page import BasePage
from locators.locators import (
    COOKIE_BUTTON,
    LOGO_SCOOTER,
    LOGO_YANDEX,
    ORDER_BUTTON_HEADER,
    ORDER_BUTTON_BOTTOM,
    FAQ_BUTTON,
    FAQ_PANEL,
)


class MainPage(BasePage):

    def close_cookie_banner(self):
        try:
            self.wait_for_element_clickable(COOKIE_BUTTON, timeout=5).click()
        except Exception:
            pass

    def click_order_button_header(self):
        self.click(ORDER_BUTTON_HEADER)

    def click_order_button_bottom(self):
        element = self.scroll_into_view(ORDER_BUTTON_BOTTOM)
        time.sleep(0.3)
        self.js_click(element)

    def click_faq_question(self, question_text):
        locator = FAQ_BUTTON(question_text)
        element = self.scroll_into_view(locator)
        self.js_click(element)

    def get_faq_answer_text(self, question_text):
        locator = FAQ_PANEL(question_text)
        return self.get_text(locator)

    def click_logo_scooter(self):
        self.click(LOGO_SCOOTER)

    def get_logo_yandex_href(self):
        element = self.wait_for_element(LOGO_YANDEX)
        return element.get_attribute("href")

    def click_logo_yandex(self):
        handles_before = self.driver.window_handles
        self.click(LOGO_YANDEX)
        return self.wait_for_new_window(handles_before)
