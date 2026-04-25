"""
Simple Selenium login test.

This is a portfolio sample only.
Use safe demo credentials and never commit real passwords or private company URLs.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


LOGIN_URL = "https://example-app.com/login"
EMAIL = "testuser@example.com"
PASSWORD = "Password123"


def test_login_flow():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)

    try:
        driver.get(LOGIN_URL)

        wait = WebDriverWait(driver, 10)

        email_input = wait.until(EC.visibility_of_element_located((By.NAME, "email")))
        password_input = driver.find_element(By.NAME, "password")
        login_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Login') or contains(text(), 'Sign in')]")

        email_input.send_keys(EMAIL)
        password_input.send_keys(PASSWORD)
        login_button.click()

        wait.until(EC.url_contains("dashboard"))

        assert "dashboard" in driver.current_url.lower()
        print("Login test passed successfully.")

    except Exception as error:
        print(f"Login test failed: {error}")
        raise

    finally:
        driver.quit()


if __name__ == "__main__":
    test_login_flow()
