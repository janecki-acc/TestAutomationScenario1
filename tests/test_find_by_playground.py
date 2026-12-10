from selenium import webdriver
from selenium.webdriver.common.by import By


def test_find_elements_css_vs_xpath():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.herokuapp.com/styled/find-by-playground-test.html"
        )

        # Znajdujemy elementy za pomocą CSS
        css_elements = driver.find_elements(
            By.CSS_SELECTOR, "p.normal"
        )

        # Znajdujemy elementy za pomocą XPath
        xpath_elements = driver.find_elements(
            By.XPATH, "//p[@class='normal']"
        )

        # Sprawdzamy liczbę elementów
        assert len(css_elements) == 41
        assert len(xpath_elements) == 41

        # Porównujemy teksty znalezionych elementów
        css_texts = [element.text for element in css_elements]
        xpath_texts = [element.text for element in xpath_elements]

        assert css_texts == xpath_texts

        # Sprawdzamy pierwszy element
        first_element = driver.find_element(
            By.ID, "p1"
        )

        assert first_element.text == "This is a paragraph text"

    finally:
        driver.quit()