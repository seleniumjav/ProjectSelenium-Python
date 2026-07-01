import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

GRID_URL = "http://localhost:4444/wd/hub"


class DriverFactory:

    @staticmethod
    def get_driver(browser):

        if browser.lower() == "chrome":

            options = ChromeOptions()

            driver = webdriver.Remote(
                command_executor=GRID_URL,
                options=options
            )

        elif browser.lower() == "edge":

            options = EdgeOptions()

            driver = webdriver.Remote(
                command_executor=GRID_URL,
                options=options
            )

        else:
            raise Exception("Browser not supported")

        driver.maximize_window()
        return driver


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser Name"
    )


@pytest.fixture()
def driver(request):

    browser = request.config.getoption("--browser")

    driver = DriverFactory.get_driver(browser)

    yield driver

    driver.quit()