import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait


URL = "https://testpages.eviltester.com/pages/interaction/javascript-events/"


@pytest.fixture
def driver():

    browser = webdriver.Chrome()
    browser.maximize_window()

    yield browser

    browser.quit()


@pytest.mark.parametrize(
    "button_id",
    [
        "onblur",
        "onclick",
        "oncontextmenu",
        "ondoubleclick",
        "onfocus",
        "onkeydown",
        "onkeyup",
        "onkeypress",
        "onmouseover",
        "onmouseleave",
        "onmousedown",
    ]
)
def test_javascript_events(driver, button_id):

    # Otwieramy stronę
    driver.get(URL)

    # Znajdujemy przycisk
    button = driver.find_element(By.ID, button_id)

    # Sprawdzamy stan początkowy
    assert button.is_enabled()

    assert button.get_dom_attribute(
        "class"
    ) == "styled-click-button"

    # Przewijamy stronę bez animacji
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
        button
    )

    # Przygotowujemy ActionChains
    actions = ActionChains(driver)

    # ONBLUR
    if button_id == "onblur":

        driver.execute_script(
            "arguments[0].focus();",
            button
        )

        driver.execute_script(
            "arguments[0].blur();",
            button
        )

    # ONCLICK
    elif button_id == "onclick":

        button.click()

    # ONCONTEXTMENU
    elif button_id == "oncontextmenu":

        actions.context_click(button).perform()

    # ONDOUBLECLICK
    elif button_id == "ondoubleclick":

        actions.double_click(button).perform()

    # ONFOCUS
    elif button_id == "onfocus":

        driver.execute_script(
            "arguments[0].focus();",
            button
        )

    # ONKEYDOWN
    elif button_id == "onkeydown":

        actions.click(button).key_down(
            Keys.SHIFT
        ).key_up(
            Keys.SHIFT
        ).perform()

    # ONKEYUP
    elif button_id == "onkeyup":

        actions.click(button).key_down(
            Keys.SHIFT
        ).key_up(
            Keys.SHIFT
        ).perform()

    # ONKEYPRESS
    elif button_id == "onkeypress":

        actions.click(button).send_keys("a").perform()

    # ONMOUSEOVER
    elif button_id == "onmouseover":

        actions.move_to_element(button).perform()

    # ONMOUSELEAVE
    elif button_id == "onmouseleave":

        actions.move_to_element(button).move_by_offset(
            200, 0
        ).perform()

    # ONMOUSEDOWN
    elif button_id == "onmousedown":

        actions.move_to_element(
            button
        ).click_and_hold().release().perform()

    # Czekamy na rezultat zdarzenia
    wait = WebDriverWait(driver, 10)

    status = driver.find_element(
        By.ID,
        f"{button_id}status"
    )

    wait.until(
        lambda d: status.text == "Event Triggered"
    )

    # Sprawdzamy komunikat
    assert status.text == "Event Triggered"

    # Sprawdzamy zmianę klasy CSS
    assert button.get_dom_attribute(
        "class"
    ) == "styled-click-button-triggered"