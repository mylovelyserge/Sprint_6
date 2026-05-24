import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service

from test_data import Config


@pytest.fixture
def driver():
    firefox_driver = webdriver.Firefox(service=Service(), options=Options())
    firefox_driver.implicitly_wait(0)
    firefox_driver.get(Config.BASE_URL)
    yield firefox_driver
    firefox_driver.quit()
