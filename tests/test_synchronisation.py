from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


URL = "https://testpages.eviltester.com/challenges/synchronization/dynamic-buttons-01/"


def test_dynamic_buttons():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get(URL)

        wait = WebDriverWait(driver, 15)

        buttons = [
            ("button00", "start"),
            ("button01", "One"),
            ("button02", "Two"),
            ("button03", "Three"),
        ]

        for button_id, expected_text in buttons:

            # Czekamy na pojawienie się przycisku
            button = wait.until(
                EC.presence_of_element_located(
                    (By.ID, button_id)
                )
            )

            # Sprawdzamy tekst
            assert button.text == expected_text

            # Przewijamy stronę do przycisku
            driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
                button
            )

            # Czekamy, aż przycisk będzie aktywny
            button = wait.until(
                EC.element_to_be_clickable(
                    (By.ID, button_id)
                )
            )

            # Klikamy
            button.click()

        # Czekamy na komunikat końcowy
        wait.until(
            lambda d: "All Buttons Clicked" in
            d.find_element(By.TAG_NAME, "body").text
        )

        # Sprawdzamy rezultat
        assert "All Buttons Clicked" in driver.find_element(
            By.TAG_NAME, "body"
        ).text

    finally:
        driver.quit()