import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service

from test_data import Config

FIREFOX_BINARY = "/Applications/Firefox.app/Contents/MacOS/firefox"


@pytest.fixture
def driver():
    options = Options()
    options.binary_location = FIREFOX_BINARY
    service = Service()
    firefox_driver = webdriver.Firefox(service=service, options=options)
    firefox_driver.implicitly_wait(0)
    firefox_driver.get(Config.BASE_URL)
    yield firefox_driver
    firefox_driver.quit()
