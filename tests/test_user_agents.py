import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


URL = "https://testpages.eviltester.com/pages/mobile/user-agent-redirect/"

MOBILE_USER_AGENT = (
    "Mozilla/5.0 (Linux; Android 13; Pixel 7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Mobile Safari/537.36"
)


@pytest.fixture
def driver():

    browser = webdriver.Chrome()

    try:
        browser.maximize_window()
        yield browser

    finally:
        browser.quit()


def test_desktop_user_agent(driver):

    # Otwieramy stronę
    driver.get(URL)

    # Sprawdzamy User-Agent
    user_agent = driver.execute_script(
        "return navigator.userAgent;"
    )

    assert "Windows" in user_agent

    # Przechodzimy do strony wykrywającej urządzenie
    driver.get(
        "https://testpages.eviltester.com/pages/mobile/user-agent-redirect/go"
    )

    # Czekamy na nagłówek
    heading = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.TAG_NAME, "h1"))
    )

    # Sprawdzamy wersję Desktop
    assert "Desktop" in heading.text


def test_mobile_user_agent():

    # Konfigurujemy mobilny User-Agent
    options = webdriver.ChromeOptions()

    options.add_argument(
        f"--user-agent={MOBILE_USER_AGENT}"
    )

    driver = webdriver.Chrome(options=options)

    try:
        driver.maximize_window()

        # Otwieramy stronę
        driver.get(URL)

        # Odczytujemy User-Agent
        user_agent = driver.execute_script(
            "return navigator.userAgent;"
        )

        assert "Android" in user_agent
        assert "Mobile" in user_agent

        # Przechodzimy do strony wykrywającej urządzenie
        driver.get(
            "https://testpages.eviltester.com/pages/mobile/user-agent-redirect/go"
        )

        # Czekamy na nagłówek
        heading = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.TAG_NAME, "h1"))
        )

        # Sprawdzamy wersję Mobile
        assert "Mobile" in heading.text

    finally:
        driver.quit()