from selenium import webdriver
from selenium.webdriver.common.by import By


def test_find_element_by_id():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/locator-approaches/"
        )

        # Znajdujemy element po ID
        element = driver.find_element(
            By.ID, "find-by-id"
        )

        # Sprawdzamy tekst
        assert element.text == "id li"

        # Sprawdzamy identyfikator
        assert element.get_dom_attribute("id") == "find-by-id"

    finally:
        driver.quit()

def test_find_element_by_class_name():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/locator-approaches/"
        )

        # Znajdujemy element po klasie CSS
        element = driver.find_element(
            By.CLASS_NAME, "find-by-class-name"
        )

        # Sprawdzamy tekst elementu
        assert element.text == "className li"

        # Sprawdzamy atrybut class
        assert element.get_dom_attribute("class") == "find-by-class-name"

    finally:
        driver.quit()

def test_find_element_by_name():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/locator-approaches/"
        )

        # Znajdujemy przycisk po atrybucie name
        button = driver.find_element(
            By.NAME, "find-by-name"
        )

        # Sprawdzamy tekst przycisku
        assert button.text == "name button"

        # Sprawdzamy atrybut name
        assert button.get_dom_attribute("name") == "find-by-name"

        # Sprawdzamy widoczność i aktywność
        assert button.is_displayed()
        assert button.is_enabled()

    finally:
        driver.quit()

def test_find_element_by_css_selector():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/locator-approaches/"
        )

        # Znajdujemy element za pomocą CSS Selector
        element = driver.find_element(
            By.CSS_SELECTOR, "li.by-css"
        )

        # Sprawdzamy tekst
        assert element.text == "by css li"

        # Sprawdzamy klasę
        assert element.get_dom_attribute("class") == "by-css"

    finally:
        driver.quit()

def test_find_element_by_xpath():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/locator-approaches/"
        )

        # Znajdujemy span za pomocą XPath
        span = driver.find_element(
            By.XPATH, "//span[@id='child-of-li']"
        )

        # Sprawdzamy tekst
        assert span.text == "by xpath"

        # Znajdujemy nadrzędny element li
        li = driver.find_element(
            By.XPATH, "//li[.//span[@id='child-of-li']]"
        )

        # Sprawdzamy, czy li zawiera odpowiedni span
        assert li.find_element(
            By.XPATH, ".//span[@id='child-of-li']"
        ).text == "by xpath"

    finally:
        driver.quit()


def test_find_element_by_link_text():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/locator-approaches/"
        )

        # Znajdujemy link po pełnym tekście
        link = driver.find_element(
            By.LINK_TEXT, "full link text link"
        )

        assert link.text == "full link text link"
        assert link.get_dom_attribute("href") == "#approaches"

    finally:
        driver.quit()


def test_find_element_by_partial_link_text():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/locator-approaches/"
        )

        # Znajdujemy link po fragmencie tekstu
        link = driver.find_element(
            By.PARTIAL_LINK_TEXT, "partial link"
        )

        assert link.text == "partial link text link"
        assert link.get_dom_attribute("href") == "#approaches"

    finally:
        driver.quit()

def test_find_element_by_testid():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/locator-approaches/"
        )

        # Znajdujemy element po data-testid
        element = driver.find_element(
            By.CSS_SELECTOR, '[data-testid="testid"]'
        )

        # Sprawdzamy tekst
        assert element.text == "testid li"

        # Sprawdzamy atrybut
        assert element.get_dom_attribute("data-testid") == "testid"

    finally:
        driver.quit()

def test_find_element_by_alt():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/locator-approaches/"
        )

        # Znajdujemy obraz po atrybucie alt
        image = driver.find_element(
            By.CSS_SELECTOR,
            'img[alt="an image of a button"]'
        )

        # Sprawdzamy atrybut alt
        assert image.get_dom_attribute("alt") == "an image of a button"

        # Sprawdzamy identyfikator
        assert image.get_dom_attribute("id") == "image-button"

        # Sprawdzamy widoczność
        assert image.is_displayed()

    finally:
        driver.quit()

def test_find_element_by_wrapped_label():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/locator-approaches/"
        )

        # Znajdujemy input wewnątrz label
        input_element = driver.find_element(
            By.CSS_SELECTOR,
            'label input[name="input-value"]'
        )

        # Sprawdzamy wartość pola
        assert input_element.get_attribute("value") == "input value"

        # Sprawdzamy typ pola
        assert input_element.get_dom_attribute("type") == "text"

    finally:
        driver.quit()
def test_find_element_by_label_for():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/locator-approaches/"
        )

        # Znajdujemy etykietę
        label = driver.find_element(
            By.CSS_SELECTOR,
            'label[for="labeled-input"]'
        )

        # Sprawdzamy tekst etykiety
        assert label.text == "label for"

        # Pobieramy ID powiązanego pola
        input_id = label.get_dom_attribute("for")

        # Znajdujemy pole po ID
        input_element = driver.find_element(
            By.ID, input_id
        )

        # Sprawdzamy, czy pole istnieje i jest aktywne
        assert input_element.is_enabled()

    finally:
        driver.quit()

def test_find_element_by_placeholder():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/locator-approaches/"
        )

        # Znajdujemy pole po placeholder
        input_element = driver.find_element(
            By.CSS_SELECTOR,
            'input[placeholder="inputplaceholder"]'
        )

        # Sprawdzamy placeholder
        assert input_element.get_dom_attribute(
            "placeholder"
        ) == "inputplaceholder"

        # Sprawdzamy name
        assert input_element.get_dom_attribute("name") == "by-placeholder"

        # Sprawdzamy początkową wartość
        assert input_element.get_attribute("value") == "find by placeholder"

        # Sprawdzamy aktywność
        assert input_element.is_enabled()

    finally:
        driver.quit()


def test_find_element_by_title():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/locator-approaches/"
        )

        # Znajdujemy element po atrybucie title
        element = driver.find_element(
            By.CSS_SELECTOR,
            'li[title="li with title"]'
        )

        # Sprawdzamy tekst elementu
        assert element.text == "titled li"

        # Sprawdzamy atrybut title
        assert element.get_dom_attribute("title") == "li with title"

    finally:
        driver.quit()

def test_find_element_by_role():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/locator-approaches/"
        )

        # Znajdujemy element po atrybucie role
        element = driver.find_element(
            By.CSS_SELECTOR,
            'li[role="presentation"]'
        )

        # Sprawdzamy tekst elementu
        assert element.text == "presentation role li"

        # Sprawdzamy atrybut role
        assert element.get_dom_attribute("role") == "presentation"

    finally:
        driver.quit()