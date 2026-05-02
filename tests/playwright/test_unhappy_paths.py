import time
import uuid
from pathlib import Path

import pytest

from pages.playwright_pages import DemoblazePlaywrightPage


PASSWORD = "Password123"
ROOT = Path(__file__).resolve().parents[2]
SCREENSHOTS = ROOT / "screenshots"


def new_user():
    return f"week5_pw_{int(time.time())}_{uuid.uuid4().hex[:5]}"


def save(page, name):
    SCREENSHOTS.mkdir(exist_ok=True)
    page.screenshot(path=str(SCREENSHOTS / name), full_page=True)


@pytest.mark.playwright
def test_invalid_input_login_unknown_user(page):
    site = DemoblazePlaywrightPage(page)

    # Arrange
    site.open_home()

    # Act
    text = site.login_alert(new_user(), PASSWORD)

    # Assert
    assert text == "User does not exist."
    save(page, "01_invalid_input.png")


@pytest.mark.playwright
def test_boundary_edge_empty_signup(page):
    site = DemoblazePlaywrightPage(page)

    # Arrange
    site.open_home()

    # Act
    text = site.signup_alert("", "")

    # Assert
    assert text == "Please fill out Username and Password."
    save(page, "02_boundary_edge.png")


@pytest.mark.playwright
def test_equivalence_class_wrong_password(page):
    site = DemoblazePlaywrightPage(page)
    username = new_user()

    # Arrange
    site.open_home()
    assert site.signup_alert(username, PASSWORD) == "Sign up successful."

    # Act
    text = site.login_alert(username, "WrongPassword123")

    # Assert
    assert text == "Wrong password."
    save(page, "03_equivalence_class.png")


@pytest.mark.playwright
def test_exception_handling_empty_order_fields(page):
    site = DemoblazePlaywrightPage(page)

    # Arrange
    site.open_home()
    assert site.add_first_product_to_cart() in ["Product added", "Product added."]
    site.open_cart()

    # Act
    text = site.order_with_empty_fields()

    # Assert
    assert text == "Please fill out Name and Creditcard."
    save(page, "04_exception_handling.png")


@pytest.mark.playwright
def test_business_logic_duplicate_signup(page):
    site = DemoblazePlaywrightPage(page)
    username = new_user()

    # Arrange
    site.open_home()
    assert site.signup_alert(username, PASSWORD) == "Sign up successful."
    site.open_home()

    # Act
    text = site.signup_alert(username, PASSWORD)

    # Assert
    assert text == "This user already exist."
    save(page, "05_business_logic.png")
