import time

from selenium import webdriver


def testOne():
    global driver
    url="http://localhost:4444"
    driver=webdriver.Remote(
        command_executor=url,
        options=webdriver.ChromeOptions()
    )

    time.sleep(3)
    driver.get("https://omayo.blogspot.com/")
    time.sleep(3)
    driver.quit()
