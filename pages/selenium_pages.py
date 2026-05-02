import re

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = "https://www.demoblaze.com/index.html"
CART_URL = "https://www.demoblaze.com/cart.html"

PHONE_TITLES = {
    "Samsung galaxy s6",
    "Nokia lumia 1520",
    "Nexus 6",
    "Samsung galaxy s7",
    "Iphone 6 32gb",
    "Sony xperia z5",
    "HTC One M9",
}


class DemoblazePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def click(self, by, value):
        item = self.wait.until(EC.element_to_be_clickable((by, value)))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();",
            item,
        )

    def open_home(self):
        self.driver.get(BASE_URL)
        self.wait_for_products()

    def wait_for_products(self):
        self.wait.until(
            lambda d: len(d.find_elements(By.CSS_SELECTOR, "#tbodyid .card-title a")) > 0
        )

    def signup(self, username, password):
        self.click(By.ID, "signin2")
        self.wait.until(EC.visibility_of_element_located((By.ID, "sign-username")))
        self.driver.find_element(By.ID, "sign-username").send_keys(username)
        self.driver.find_element(By.ID, "sign-password").send_keys(password)
        self.click(By.CSS_SELECTOR, "#signInModal button.btn-primary")
        text = self.take_alert()
        if text == "Sign up successful.":
            self.open_home()
        return text

    def login(self, username, password):
        self.click(By.ID, "login2")
        self.wait.until(EC.visibility_of_element_located((By.ID, "loginusername")))
        self.driver.find_element(By.ID, "loginusername").send_keys(username)
        self.driver.find_element(By.ID, "loginpassword").send_keys(password)
        self.click(By.CSS_SELECTOR, "#logInModal button.btn-primary")

    def wait_for_login(self, username):
        self.wait.until(
            EC.text_to_be_present_in_element((By.ID, "nameofuser"), f"Welcome {username}")
        )

    def username_text(self):
        return self.driver.find_element(By.ID, "nameofuser").text

    def login_modal_closed(self):
        modal = self.driver.find_element(By.ID, "logInModal")
        return not modal.is_displayed()

    def logout(self):
        self.click(By.ID, "logout2")
        self.wait.until(EC.visibility_of_element_located((By.ID, "login2")))

    def is_logged_out(self):
        login_visible = self.driver.find_element(By.ID, "login2").is_displayed()
        name_hidden = not self.driver.find_element(By.ID, "nameofuser").is_displayed()
        return login_visible and name_hidden

    def send_contact_message(self):
        self.click(By.LINK_TEXT, "Contact")
        self.wait.until(EC.visibility_of_element_located((By.ID, "recipient-email")))
        self.driver.find_element(By.ID, "recipient-email").send_keys("student@example.com")
        self.driver.find_element(By.ID, "recipient-name").send_keys("Student")
        self.driver.find_element(By.ID, "message-text").send_keys("Hello from week5")
        self.click(By.CSS_SELECTOR, "#exampleModal button.btn-primary")
        return self.take_alert()

    def take_alert(self):
        alert = self.wait.until(EC.alert_is_present())
        text = alert.text
        alert.accept()
        return text

    def product_titles(self):
        self.wait_for_products()
        items = self.driver.find_elements(By.CSS_SELECTOR, "#tbodyid .card-title a")
        return [item.text.strip() for item in items if item.text.strip()]

    def product_count(self):
        self.wait_for_products()
        return len(self.driver.find_elements(By.CSS_SELECTOR, "#tbodyid .card"))

    def first_product_info(self):
        self.wait_for_products()
        title = self.driver.find_elements(By.CSS_SELECTOR, "#tbodyid .card-title a")[0].text
        price = self.driver.find_elements(By.CSS_SELECTOR, "#tbodyid .card h5")[0].text
        return title.strip(), price.strip()

    def open_first_product(self):
        title, price = self.first_product_info()
        self.click(By.CSS_SELECTOR, "#tbodyid .card-title a")
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".name")))
        return title, price

    def detail_title(self):
        return self.driver.find_element(By.CSS_SELECTOR, ".name").text.strip()

    def detail_price(self):
        return self.driver.find_element(By.CSS_SELECTOR, ".price-container").text.strip()

    def filter_phones(self):
        self.click(By.LINK_TEXT, "Phones")
        self.wait.until(lambda d: len(self.product_titles()) == len(PHONE_TITLES))

    def add_first_product_to_cart(self):
        title, price = self.open_first_product()
        self.click(By.LINK_TEXT, "Add to cart")
        return title, price, self.take_alert()

    def open_cart(self):
        self.driver.get(CART_URL)
        self.wait.until(EC.presence_of_element_located((By.ID, "tbodyid")))

    def cart_titles(self):
        rows = self.driver.find_elements(By.CSS_SELECTOR, "#tbodyid tr")
        titles = []
        for row in rows:
            cells = row.find_elements(By.TAG_NAME, "td")
            if len(cells) >= 2:
                titles.append(cells[1].text.strip())
        return titles

    def wait_for_cart_item(self, title):
        self.wait.until(lambda d: title in self.cart_titles())

    def cart_count(self):
        return len(self.driver.find_elements(By.CSS_SELECTOR, "#tbodyid tr"))

    def place_order(self, name, card):
        self.click(By.XPATH, "//button[text()='Place Order']")
        self.wait.until(EC.visibility_of_element_located((By.ID, "orderModal")))
        self.driver.find_element(By.ID, "name").send_keys(name)
        self.driver.find_element(By.ID, "country").send_keys("USA")
        self.driver.find_element(By.ID, "city").send_keys("Chicago")
        self.driver.find_element(By.ID, "card").send_keys(card)
        self.driver.find_element(By.ID, "month").send_keys("04")
        self.driver.find_element(By.ID, "year").send_keys("2026")
        self.click(By.CSS_SELECTOR, "#orderModal button.btn-primary")
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".sweet-alert")))
        return self.driver.find_element(By.CSS_SELECTOR, ".sweet-alert").text

    def delete_first_cart_item(self):
        self.click(By.LINK_TEXT, "Delete")

    def wait_until_product_is_gone(self, title):
        self.wait.until(lambda d: title not in self.cart_titles())

    def go_next(self):
        old_titles = self.product_titles()
        self.click(By.ID, "next2")
        self.wait.until(lambda d: self.product_titles() != old_titles)

    def go_previous(self, original_titles):
        # Demoblaze needs 0 here to really go back to the first page.
        self.driver.execute_script("document.getElementById('prev2').value = 0")
        self.click(By.ID, "prev2")
        self.wait.until(lambda d: self.product_titles() == original_titles)

    def order_id(self, text):
        match = re.search(r"Id:\s*(\d+)", text)
        return match.group(1) if match else ""
