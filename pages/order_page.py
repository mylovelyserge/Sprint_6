import time

from pages.base_page import BasePage
from locators.locators import (
    FIRST_NAME_INPUT,
    LAST_NAME_INPUT,
    ADDRESS_INPUT,
    METRO_INPUT,
    METRO_OPTION,
    PHONE_INPUT,
    NEXT_BUTTON,
    DATE_INPUT,
    DATE_FIRST_AVAILABLE,
    RENTAL_DROPDOWN,
    RENTAL_OPTION,
    COLOR_BLACK,
    COLOR_GREY,
    COMMENT_INPUT,
    ORDER_SUBMIT_BUTTON,
    CONFIRM_YES,
    SUCCESS_HEADER,
)


class OrderPage(BasePage):

    def fill_step1(self, first_name, last_name, address, metro, phone):
        self.type_text(FIRST_NAME_INPUT, first_name)
        self.type_text(LAST_NAME_INPUT, last_name)
        self.type_text(ADDRESS_INPUT, address)
        self._select_metro(metro)
        self.type_text(PHONE_INPUT, phone)

    def _select_metro(self, metro_name):
        self.type_text(METRO_INPUT, metro_name)
        time.sleep(0.8)
        options = self.wait_for_elements(METRO_OPTION)
        for opt in options:
            if metro_name.lower() in opt.text.lower():
                opt.click()
                return
        options[0].click()

    def click_next(self):
        self.click(NEXT_BUTTON)
        time.sleep(0.5)

    def fill_step2(self, rental, color, comment=""):
        self._pick_first_available_date()
        self._select_rental(rental)
        self._select_color(color)
        if comment:
            self.type_text(COMMENT_INPUT, comment)

    def _pick_first_available_date(self):
        from locators.locators import DATE_NEXT_MONTH_BTN
        self.click(DATE_INPUT)
        time.sleep(0.5)
        self.js_click(self.wait_for_element(DATE_NEXT_MONTH_BTN))
        time.sleep(0.3)
        days = self.wait_for_elements(DATE_FIRST_AVAILABLE)
        self.js_click(days[0])
        time.sleep(0.3)

    def _select_rental(self, rental_text):
        self.click(RENTAL_DROPDOWN)
        time.sleep(0.3)
        self.click(RENTAL_OPTION(rental_text))

    def _select_color(self, color):
        locator = COLOR_BLACK if color == "black" else COLOR_GREY
        element = self.wait_for_element_clickable(locator)
        self.js_click(element)

    def click_order(self):
        self.click(ORDER_SUBMIT_BUTTON)
        time.sleep(0.5)

    def confirm_order(self):
        self.click(CONFIRM_YES)
        time.sleep(1)

    def is_success_modal_shown(self):
        return self.is_element_present(SUCCESS_HEADER)
