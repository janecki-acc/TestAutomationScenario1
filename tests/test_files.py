import time
import tempfile
from pathlib import Path

import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://testpages.eviltester.com/pages/files/file-upload/"


def test_file_upload():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get(URL)

        # Ścieżka do katalogu głównego projektu
        project_dir = Path(__file__).resolve().parent.parent

        # Ścieżka do pliku testowego
        file_path = project_dir / "test_data" / "sample_upload.txt"

        # Sprawdzamy, czy plik istnieje
        assert file_path.is_file(), f"Nie znaleziono pliku: {file_path}"

        # Znajdujemy pole wyboru pliku
        file_input = driver.find_element(By.ID, "fileinput")

        # Przekazujemy bezwzględną ścieżkę do pliku
        file_input.send_keys(str(file_path))

        # Sprawdzamy, czy wybrano właściwy plik
        assert file_input.get_attribute("value").endswith(
            "sample_upload.txt"
        )

        # Wybieramy A General File
        general_file = driver.find_element(By.ID, "itsafile")

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            general_file
        )

        general_file.click()

        # Sprawdzamy zaznaczenie
        assert general_file.is_selected()

        # Znajdujemy przycisk Upload
        upload_button = driver.find_element(
            By.CSS_SELECTOR,
            'input[name="upload"][type="submit"]'
        )

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            upload_button
        )

        # Wysyłamy formularz
        upload_button.click()

        # Czekamy na wynik operacji
        wait = WebDriverWait(driver, 15)

        wait.until(
            EC.url_changes(URL)
        )

        # Sprawdzamy, czy przeszliśmy na inną stronę
        assert driver.current_url != URL

    finally:
        driver.quit()


DOWNLOAD_URL = (
    "https://testpages.eviltester.com/pages/files/file-downloads/"
)


@pytest.mark.parametrize(
    "locator",
    [
        (By.ID, "server-fetch-data-object"),
        (By.ID, "server-fetch-uri-encoded"),
        (By.ID, "generate-data-object"),
        (By.ID, "generate-uri-encoded"),
        (By.CSS_SELECTOR, 'button[onclick="directDownload()"]'),
        (By.ID, "direct-download-a"),
        (By.ID, "direct-download-window-a"),
        (By.ID, "server-download-a"),
        (By.ID, "post-getserver-download"),
    ],
    ids=[
        "fetch-data-object",
        "fetch-uri-encoded",
        "generate-data-object",
        "generate-uri-encoded",
        "controlled-direct-download",
        "direct-link-download",
        "direct-link-new-window",
        "server-download",
        "post-get-server",
    ]
)
def test_file_download(locator):
    # Tworzymy tymczasowy folder pobierania
    with tempfile.TemporaryDirectory() as download_dir:

        options = webdriver.ChromeOptions()

        # Konfiguracja Chrome
        prefs = {
            "download.default_directory": download_dir,
            "download.prompt_for_download": False,
            "download.directory_upgrade": True,
            "safebrowsing.enabled": True,
        }

        options.add_experimental_option("prefs", prefs)

        driver = webdriver.Chrome(options=options)

        try:
            driver.maximize_window()

            # Zezwalamy na pobieranie plików
            driver.execute_cdp_cmd(
                "Page.setDownloadBehavior",
                {
                    "behavior": "allow",
                    "downloadPath": download_dir
                }
            )

            # Otwieramy stronę
            driver.get(DOWNLOAD_URL)

            wait = WebDriverWait(driver, 15)

            # Znajdujemy przycisk lub link
            element = wait.until(
                EC.presence_of_element_located(locator)
            )

            # Przewijamy stronę
            driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
                element
            )

            # Klikamy
            element.click()

            # Czekamy na zakończenie pobierania
            downloaded_file = None
            end_time = time.monotonic() + 20

            while time.monotonic() < end_time:

                files = [
                    file
                    for file in Path(download_dir).iterdir()
                    if file.is_file()
                       and not file.name.endswith(
                        (".crdownload", ".tmp")
                    )
                ]

                incomplete_files = list(
                    Path(download_dir).glob("*.crdownload")
                )

                if files and not incomplete_files:
                    downloaded_file = files[0]
                    break

                time.sleep(0.5)

            # Sprawdzamy, czy plik został pobrany
            assert downloaded_file is not None, (
                f"Nie pobrano pliku dla lokalizatora: {locator}"
            )

            # Sprawdzamy rozmiar pliku
            assert downloaded_file.stat().st_size > 0

            print(
                f"Pobrano: {downloaded_file.name}, "
                f"rozmiar: {downloaded_file.stat().st_size} B"
            )

        finally:
            driver.quit()
