import time
import uuid

import pytest
from selenium import webdriver


BASE_URL = "https://www.demoblaze.com/index.html"


def pytest_addoption(parser):
    parser.addoption(
        "--selenium-browser",
        action="store",
        default="chrome",
        choices=["chrome", "safari", "all"],
        help="Browser for Selenium tests",
    )


def pytest_generate_tests(metafunc):
    if "selenium_browser" in metafunc.fixturenames:
        choice = metafunc.config.getoption("--selenium-browser")
        browsers = ["chrome", "safari"] if choice == "all" else [choice]
        metafunc.parametrize("selenium_browser", browsers)


@pytest.fixture
def driver(selenium_browser):
    if selenium_browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--window-size=1280,900")
        driver = webdriver.Chrome(options=options)
    else:
        driver = webdriver.Safari()
        driver.set_window_size(1280, 900)

    driver.get(BASE_URL)
    driver.delete_all_cookies()
    driver.execute_script("window.localStorage.clear(); window.sessionStorage.clear();")

    yield driver

    driver.quit()


@pytest.fixture
def username(selenium_browser):
    now = str(int(time.time()))
    short_id = uuid.uuid4().hex[:5]
    return f"week5_{selenium_browser}_{now}_{short_id}"
