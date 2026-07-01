def test_google(driver, browser):

    driver.get("https://www.google.com")

    print(f"\nRunning on {browser}")

    assert "Google" in driver.title