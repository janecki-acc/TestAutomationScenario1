from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_checkbox_and_radio_buttons():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/forms/basic-inputs/"
        )

        # Znajdujemy checkbox
        checkbox = driver.find_element(
            By.ID, "checkbox-input"
        )

        # Sprawdzamy stan początkowy
        assert not checkbox.is_selected()

        # Przewijamy stronę do checkboxa
        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            checkbox
        )

        # Zaznaczamy checkbox
        checkbox.click()

        assert checkbox.is_selected()

        # Znajdujemy radio buttons
        radio_one = driver.find_element(
            By.ID, "radio-input-1"
        )

        radio_two = driver.find_element(
            By.ID, "radio-input-2"
        )

        # Wybieramy pierwszą opcję
        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            radio_one
        )

        radio_one.click()

        assert radio_one.is_selected()
        assert not radio_two.is_selected()

        # Zmieniamy wybór na drugą opcję
        radio_two.click()

        assert radio_two.is_selected()
        assert not radio_one.is_selected()

    finally:
        driver.quit()

def test_form_reset():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/forms/basic-inputs/"
        )

        checkbox = driver.find_element(
            By.ID, "checkbox-input"
        )

        radio_one = driver.find_element(
            By.ID, "radio-input-1"
        )

        radio_two = driver.find_element(
            By.ID, "radio-input-2"
        )

        # Zapamiętujemy stan początkowy
        initial_checkbox = checkbox.is_selected()
        initial_radio_one = radio_one.is_selected()
        initial_radio_two = radio_two.is_selected()

        # Przewijamy do checkboxa
        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            checkbox
        )

        # Zmieniamy stan formularza
        if not checkbox.is_selected():
            checkbox.click()

        radio_two.click()

        # Znajdujemy Reset
        reset_button = driver.find_element(
            By.CSS_SELECTOR,
            'input[type="reset"]'
        )

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            reset_button
        )

        reset_button.click()

        # Sprawdzamy przywrócenie stanu
        assert checkbox.is_selected() == initial_checkbox
        assert radio_one.is_selected() == initial_radio_one
        assert radio_two.is_selected() == initial_radio_two

    finally:
        driver.quit()

def test_form_submit():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        # Otwieramy formularz
        driver.get(
            "https://testpages.eviltester.com/pages/forms/basic-inputs/"
        )

        # Znajdujemy checkbox
        checkbox = driver.find_element(
            By.ID, "checkbox-input"
        )

        # Zaznaczamy checkbox
        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            checkbox
        )

        if not checkbox.is_selected():
            checkbox.click()

        # Wybieramy Radio Two
        radio_two = driver.find_element(
            By.ID, "radio-input-2"
        )

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            radio_two
        )

        radio_two.click()

        assert radio_two.is_selected()

        # Znajdujemy Submit
        submit_button = driver.find_element(
            By.CSS_SELECTOR,
            'input[type="submit"]'
        )

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            submit_button
        )

        # Wysyłamy formularz
        submit_button.click()

        # Czekamy na stronę wynikową
        wait = WebDriverWait(driver, 10)

        wait.until(
            EC.url_contains("/pages/forms/submit")
        )

        # Sprawdzamy nagłówek
        heading = driver.find_element(By.TAG_NAME, "h1")
        assert heading.text == "Form Submission"

        # Sprawdzamy przesłane wartości
        assert driver.find_element(
            By.ID, "_valuecheckbox"
        ).text == "on"

        assert driver.find_element(
            By.ID, "_valueradio"
        ).text == "Two"

        assert driver.find_element(
            By.ID, "_valuehidden"
        ).text == "bob"

        assert driver.find_element(
            By.ID, "_valuesubmitbutton"
        ).text == "submit"

    finally:
        driver.quit()