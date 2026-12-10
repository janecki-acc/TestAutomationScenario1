from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


def test_dynamic_attributes():

    driver = webdriver.Chrome()

    try:
        # Maksymalizujemy okno
        driver.maximize_window()

        # Otwieramy stronę
        driver.get(
            "https://testpages.eviltester.com/pages/basics/element-attribute-examples/"
        )

        # Znajdujemy akapit
        paragraph = driver.find_element(By.ID, "jsattributes")

        # Sprawdzamy początkową wartość
        assert paragraph.get_dom_attribute("nextid") == "1"

        # Znajdujemy przycisk
        button = driver.find_element(
            By.ID, "add-attribute-button"
        )

        # Sprawdzamy widoczność i aktywność
        assert button.is_displayed()
        assert button.is_enabled()

        # Przewijamy stronę bez animacji
        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            button
        )

        # Tworzymy mechanizm oczekiwania
        wait = WebDriverWait(driver, 10)

        # Klikamy przycisk 5 razy
        for i in range(1, 6):

            button.click()

            # Czekamy na zmianę nextid
            wait.until(
                lambda d: paragraph.get_dom_attribute("nextid") == str(i + 1)
            )

            # Sprawdzamy dodany atrybut
            assert paragraph.get_dom_attribute(
                f"custom-{i}"
            ) == f"value-{i}"

        # Sprawdzamy końcową wartość
        assert paragraph.get_dom_attribute("nextid") == "6"

    finally:
        driver.quit()


def test_auto_updating_attributes():

    driver = webdriver.Chrome()

    try:
        # Maksymalizujemy okno
        driver.maximize_window()

        # Otwieramy stronę
        driver.get(
            "https://testpages.eviltester.com/pages/basics/element-attribute-examples/"
        )

        # Znajdujemy element
        paragraph = driver.find_element(
            By.ID, "jsautoattributes"
        )

        # Odczytujemy początkowe wartości
        initial_name = paragraph.get_dom_attribute("name")
        initial_count = paragraph.get_dom_attribute("data-count")
        initial_dynamic = paragraph.get_dom_attribute("data-dynamic")

        # Czekamy na zmianę licznika
        wait = WebDriverWait(driver, 10)

        wait.until(
            lambda d: paragraph.get_dom_attribute("data-count") != initial_count
        )

        # Odczytujemy aktualne wartości
        updated_name = paragraph.get_dom_attribute("name")
        updated_count = paragraph.get_dom_attribute("data-count")
        updated_dynamic = paragraph.get_dom_attribute("data-dynamic")

        # Sprawdzamy wzrost licznika
        assert int(updated_count) > int(initial_count)

        # Sprawdzamy zmianę nazwy
        wait.until(
            lambda d: paragraph.get_dom_attribute("name") != initial_name
        )

        # Sprawdzamy zmianę dynamicznego atrybutu
        assert updated_dynamic != initial_dynamic

    finally:
        driver.quit()

def test_custom_attributes():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/element-attribute-examples/"
        )

        paragraph = driver.find_element(
            By.ID, "domattributes"
        )

        assert paragraph.text == "This paragraph has attributes"

        assert paragraph.get_dom_attribute("class") == "class-attribute"

        assert paragraph.get_dom_attribute(
            "custom-attrib"
        ) == "attrib in source at load"

        assert paragraph.get_dom_attribute(
            "title"
        ) == "a paragraph to test attributes on"

        assert paragraph.get_dom_attribute(
            "original-title"
        ) == "This used to be the title"

    finally:
        driver.quit()