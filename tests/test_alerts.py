from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_javascript_alert():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/alerts-javascript/"
        )

        # Znajdujemy przycisk
        button = driver.find_element(By.ID, "alertexamples")

        # Przewijamy stronę bez animacji
        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            button
        )

        # Klikamy przycisk
        button.click()

        # Czekamy na pojawienie się alertu
        wait = WebDriverWait(driver, 10)
        alert = wait.until(EC.alert_is_present())

        # Sprawdzamy tekst alertu
        assert alert.text == "I am an alert box!"

        # Zatwierdzamy alert
        alert.accept()

        # Sprawdzamy, czy alert został zamknięty
        assert not EC.alert_is_present()(driver)

    finally:
        driver.quit()

def test_javascript_confirm_ok():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/alerts-javascript/"
        )

        button = driver.find_element(By.ID, "confirmexample")

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            button
        )

        button.click()

        wait = WebDriverWait(driver, 10)
        alert = wait.until(EC.alert_is_present())

        # Zatwierdzamy OK
        alert.accept()

        # Sprawdzamy wynik
        result = driver.find_element(By.ID, "confirmretval")
        assert result.text == "true"

        explanation = driver.find_element(
            By.ID, "confirmexplanation"
        )

        assert explanation.text == "You clicked OK, confirm returned true."

    finally:
        driver.quit()


def test_javascript_confirm_cancel():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/alerts-javascript/"
        )

        button = driver.find_element(By.ID, "confirmexample")

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            button
        )

        button.click()

        wait = WebDriverWait(driver, 10)
        alert = wait.until(EC.alert_is_present())

        # Wybieramy Cancel
        alert.dismiss()

        # Sprawdzamy wynik
        result = driver.find_element(By.ID, "confirmretval")
        assert result.text == "false"

        explanation = driver.find_element(
            By.ID, "confirmexplanation"
        )

        assert explanation.text == "You clicked Cancel, confirm returned false."

    finally:
        driver.quit()