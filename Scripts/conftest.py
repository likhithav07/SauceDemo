import pytest
from selenium.webdriver import Chrome
from time import sleep


@pytest.fixture()
def setup():
    driver=Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    sleep(2)
    yield driver
    driver.close()