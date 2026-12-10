from selenium import webdriver
from selenium.webdriver.common.by import By


def test_html_table():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://testpages.eviltester.com/pages/basics/html-tag-table/"
        )

        # Znajdujemy tabelę
        table = driver.find_element(By.ID, "mytable")

        # Sprawdzamy nagłówek tabeli
        caption = table.find_element(By.TAG_NAME, "caption")
        assert caption.text == "This table has information"

        # Pobieramy wszystkie wiersze
        rows = table.find_elements(By.TAG_NAME, "tr")

        # Sprawdzamy liczbę wierszy
        assert len(rows) == 5

        # Pobieramy nagłówki kolumn
        headers = table.find_elements(By.TAG_NAME, "th")

        assert [header.text for header in headers] == [
            "Name",
            "Amount"
        ]

        # Oczekiwane dane
        expected_data = [
            ["Alan", "12"],
            ["Bob", "23"],
            ["Aleister", "33.3"],
            ["Douglas", "42"]
        ]

        # Pobieramy rzeczywiste dane
        actual_data = []

        for row in rows[1:]:

            cells = row.find_elements(By.TAG_NAME, "td")

            actual_data.append(
                [cell.text for cell in cells]
            )

        # Porównujemy dane
        assert actual_data == expected_data

        # Znajdujemy wiersz zawierający Boba
        bob_row = table.find_element(
            By.XPATH,
            ".//tr[td[1]='Bob']"
        )

        # Pobieramy komórki tego wiersza
        cells = bob_row.find_elements(By.TAG_NAME, "td")

        # Sprawdzamy dane
        assert cells[0].text == "Bob"
        assert cells[1].text == "23"

    finally:
        driver.quit()