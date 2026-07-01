from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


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

        elif browser.lower() == "firefox":

            options = FirefoxOptions()

            driver = webdriver.Remote(
                command_executor=GRID_URL,
                options=options
            )

        else:
            raise Exception("Browser not supported")

        driver.maximize_window()
        return driver