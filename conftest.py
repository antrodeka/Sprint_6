import pytest
from selenium import webdriver


@pytest.fixture(scope="function")
def driver_firefox():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()
