import re

import pytest

from pages.selenium_pages import DemoblazePage, PHONE_TITLES


PASSWORD = "Password123"


@pytest.mark.selenium
def test_valid_login(driver, username):
    page = DemoblazePage(driver)

    # Arrange
    page.open_home()
    assert page.signup(username, PASSWORD) == "Sign up successful."

    # Act
    page.login(username, PASSWORD)

    # Assert
    page.wait_for_login(username)
    assert page.username_text() == f"Welcome {username}"
    assert page.login_modal_closed()


@pytest.mark.selenium
def test_logout(driver, username):
    page = DemoblazePage(driver)

    # Arrange
    page.open_home()
    page.signup(username, PASSWORD)
    page.login(username, PASSWORD)
    page.wait_for_login(username)

    # Act
    page.logout()

    # Assert
    assert page.is_logged_out()


@pytest.mark.selenium
def test_contact_form_submission(driver):
    page = DemoblazePage(driver)

    # Arrange
    page.open_home()

    # Act
    text = page.send_contact_message()

    # Assert
    assert text == "Thanks for the message!!"


@pytest.mark.selenium
def test_products_list_loads(driver):
    page = DemoblazePage(driver)

    # Arrange
    page.open_home()

    # Act
    count = page.product_count()

    # Assert
    assert count >= 9


@pytest.mark.selenium
def test_product_details_page(driver):
    page = DemoblazePage(driver)

    # Arrange
    page.open_home()
    title, price = page.first_product_info()

    # Act
    page.open_first_product()

    # Assert
    assert "prod.html?idp_=" in driver.current_url
    assert page.detail_title() == title
    assert price in page.detail_price()


@pytest.mark.selenium
def test_category_filter(driver):
    page = DemoblazePage(driver)

    # Arrange
    page.open_home()

    # Act
    page.filter_phones()

    # Assert
    assert set(page.product_titles()).issubset(PHONE_TITLES)


@pytest.mark.selenium
def test_add_to_cart(driver):
    page = DemoblazePage(driver)

    # Arrange
    page.open_home()

    # Act
    title, price, alert = page.add_first_product_to_cart()
    page.open_cart()
    page.wait_for_cart_item(title)

    # Assert
    assert alert in ["Product added", "Product added."]
    assert page.cart_count() == 1


@pytest.mark.selenium
def test_cart_page_loads(driver):
    page = DemoblazePage(driver)

    # Arrange
    page.open_home()
    title, price, alert = page.add_first_product_to_cart()

    # Act
    page.open_cart()

    # Assert
    page.wait_for_cart_item(title)
    assert title in page.cart_titles()


@pytest.mark.selenium
def test_place_order(driver):
    page = DemoblazePage(driver)

    # Arrange
    page.open_home()
    title, price, alert = page.add_first_product_to_cart()
    page.open_cart()
    page.wait_for_cart_item(title)

    # Act
    text = page.place_order("Week Five Student", "4111111111111111")

    # Assert
    amount = re.sub(r"\D", "", price)
    assert page.order_id(text).isdigit()
    assert f"Amount: {amount} USD" in text


@pytest.mark.selenium
def test_remove_product_from_cart(driver):
    page = DemoblazePage(driver)

    # Arrange
    page.open_home()
    title, price, alert = page.add_first_product_to_cart()
    page.open_cart()
    page.wait_for_cart_item(title)

    # Act
    page.delete_first_cart_item()

    # Assert
    page.wait_until_product_is_gone(title)
    assert title not in page.cart_titles()


@pytest.mark.selenium
def test_create_account(driver, username):
    page = DemoblazePage(driver)

    # Arrange
    page.open_home()

    # Act
    signup_text = page.signup(username, PASSWORD)
    page.login(username, PASSWORD)

    # Assert
    page.wait_for_login(username)
    assert signup_text == "Sign up successful."
    assert page.username_text() == f"Welcome {username}"


@pytest.mark.selenium
def test_pagination(driver):
    page = DemoblazePage(driver)

    # Arrange
    page.open_home()
    first_page = page.product_titles()

    # Act
    page.go_next()
    second_page = page.product_titles()
    page.go_previous(first_page)

    # Assert
    assert second_page != first_page
    assert page.product_titles() == first_page
