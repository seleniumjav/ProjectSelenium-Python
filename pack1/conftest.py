from selenium import webdriver


def setup():
    global driver
    url = "http://localhost:4444"
    driver = webdriver.Remote(
        command_executor=url,
        options=webdriver.EdgeOptions()
    )