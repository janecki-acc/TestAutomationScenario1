import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


URL = "https://testpages.eviltester.com/pages/css/css-pseudo-class/"


@pytest.fixture
def driver():
    browser = webdriver.Chrome()

    try:
        browser.maximize_window()
        yield browser
    finally:
        browser.quit()


def test_hover_paragraph(driver):

    driver.get(URL)

    paragraph = driver.find_element(By.ID, "hoverpara")
    effect = driver.find_element(By.ID, "hoverparaeffect")

    assert paragraph.text == "Hover Para"

    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
        paragraph
    )

    ActionChains(driver).move_to_element(paragraph).perform()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.ID, "hoverparaeffect")
        )
    )

    assert effect.is_displayed()

    assert effect.text == (
        "You can see this paragraph now that you hovered "
        "on the above 'button'."
    )


def test_hover_div(driver):

    driver.get(URL)

    container = driver.find_element(By.ID, "hoverdiv")
    paragraph = driver.find_element(By.ID, "hoverdivpara")
    effect = driver.find_element(By.ID, "hoverdivparaeffect")
    link = driver.find_element(By.ID, "hoverlink")

    assert paragraph.text == "Hover Div"

    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
        container
    )

    ActionChains(driver).move_to_element(container).perform()

    wait = WebDriverWait(driver, 10)

    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "hoverdivparaeffect")
        )
    )

    assert effect.is_displayed()

    assert effect.text == (
        "You can see this child div content now that "
        "you hovered on the above 'button'."
    )

    assert link.is_displayed()
    assert link.text == "Can you click me?"
