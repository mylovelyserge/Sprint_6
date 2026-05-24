from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException

WAIT_TIMEOUT = 10


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def wait_for_element(self, locator, timeout=WAIT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def wait_for_element_visible(self, locator, timeout=WAIT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_element_clickable(self, locator, timeout=WAIT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_elements(self, locator, timeout=WAIT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        for _ in range(3):
            try:
                self.wait_for_element_clickable(locator).click()
                return
            except StaleElementReferenceException:
                pass

    def js_click(self, element):
        self.driver.execute_script("arguments[0].click()", element)

    def scroll_into_view(self, locator):
        element = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        return element

    def type_text(self, locator, text):
        element = self.wait_for_element_clickable(locator)
        element.click()
        element.send_keys(text)

    def get_text(self, locator):
        return self.wait_for_element_visible(locator).text

    def is_element_present(self, locator, timeout=WAIT_TIMEOUT):
        try:
            self.wait_for_element_visible(locator, timeout)
            return True
        except TimeoutException:
            return False

    def get_current_url(self):
        return self.driver.current_url

    def wait_for_new_window(self, current_handles, timeout=WAIT_TIMEOUT):
        WebDriverWait(self.driver, timeout).until(
            lambda d: len(d.window_handles) > len(current_handles)
        )
        return [h for h in self.driver.window_handles if h not in current_handles][0]

    def switch_to_window(self, handle):
        self.driver.switch_to.window(handle)

    def wait_for_url_not_blank(self, timeout=WAIT_TIMEOUT):
        WebDriverWait(self.driver, timeout).until(
            lambda d: d.current_url != "about:blank"
        )
