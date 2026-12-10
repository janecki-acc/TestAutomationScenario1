from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_basic_web_page():

    driver = webdriver.Chrome()

    try:
        # Ustawiamy rozmiar okna
        driver.set_window_size(1440, 900)

        # Otwieramy stronę
        driver.get(
            "https://testpages.eviltester.com/pages/basics/basic-web-page/"
        )

        # Sprawdzamy nagłówek
        heading = driver.find_element(By.TAG_NAME, "h1")
        assert heading.text == "Basic Web Page"

        # Sprawdzamy pierwszy akapit
        paragraph1 = driver.find_element(By.ID, "para1")
        assert paragraph1.text == "A paragraph of text"

        # Sprawdzamy drugi akapit
        paragraph2 = driver.find_element(By.ID, "para2")
        assert paragraph2.text == "Another paragraph of text"

        # Znajdujemy przycisk
        button = driver.find_element(By.ID, "button1")

        # Sprawdzamy widoczność i aktywność
        assert button.is_displayed()
        assert button.is_enabled()

        # Klikamy przycisk
        button.click()

        # Czekamy na komunikat po kliknięciu
        wait = WebDriverWait(driver, 10)

        wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, "click-message"),
                "You clicked the button!"
            )
        )

        # Sprawdzamy dokładny tekst komunikatu
        message = driver.find_element(By.ID, "click-message")
        assert message.text == "You clicked the button!"

    finally:
        driver.quit()
