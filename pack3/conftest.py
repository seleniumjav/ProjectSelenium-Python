from selenium import webdriver
import pytest
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

GRID_URL = "http://localhost:4444"


class DriverFactory:

    @staticmethod
    def get_driver(browser):

        browser = browser.lower()

        if browser == "chrome":
            options = ChromeOptions()

        elif browser == "edge":
            options =EdgeOptions()

        else:
            raise Exception(f"{browser} not supported")

        driver = webdriver.Remote(
            command_executor=GRID_URL,
            options=options
        )

        driver.maximize_window()

        return driver



def pytest_generate_tests(metafunc):

    if "browser" in metafunc.fixturenames:
        metafunc.parametrize(
            "browser",
            ["chrome", "edge"],
            scope="function"
        )

@pytest.fixture
def driver(browser):

    driver = DriverFactory.get_driver(browser)

    yield driver

    driver.quit()