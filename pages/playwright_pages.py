from playwright.sync_api import expect


BASE_URL = "https://www.demoblaze.com/index.html"
CART_URL = "https://www.demoblaze.com/cart.html"


class DemoblazePlaywrightPage:
    def __init__(self, page):
        self.page = page

    def click_and_read_alert(self, locator):
        messages = []

        def save_dialog(dialog):
            messages.append(dialog.message)
            dialog.accept()

        self.page.once("dialog", save_dialog)
        locator.click()
        self.page.wait_for_timeout(300)
        return messages[0]

    def open_home(self):
        self.page.goto(BASE_URL)
        expect(self.page.locator("#tbodyid .card-title a").first).to_be_visible(timeout=15000)

    def signup_alert(self, username, password):
        self.page.locator("#signin2").click()
        expect(self.page.locator("#sign-username")).to_be_visible()
        self.page.locator("#sign-username").fill(username)
        self.page.locator("#sign-password").fill(password)
        text = self.click_and_read_alert(
            self.page.locator("#signInModal button.btn-primary")
        )
        if text == "Sign up successful.":
            expect(self.page.locator("#signInModal")).to_be_hidden(timeout=10000)
        return text

    def login_alert(self, username, password):
        self.page.locator("#login2").click()
        expect(self.page.locator("#loginusername")).to_be_visible()
        self.page.locator("#loginusername").fill(username)
        self.page.locator("#loginpassword").fill(password)
        return self.click_and_read_alert(
            self.page.locator("#logInModal button.btn-primary")
        )

    def add_first_product_to_cart(self):
        self.page.locator("#tbodyid .card-title a").first.click()
        expect(self.page.locator(".name")).to_be_visible()
        return self.click_and_read_alert(self.page.get_by_text("Add to cart"))

    def open_cart(self):
        self.page.goto(CART_URL)
        expect(self.page.locator("#tbodyid")).to_be_visible()

    def order_with_empty_fields(self):
        expect(self.page.locator("#tbodyid tr").first).to_be_visible(timeout=15000)
        self.page.get_by_role("button", name="Place Order").click()
        expect(self.page.locator("#orderModal")).to_be_visible()
        return self.click_and_read_alert(
            self.page.locator("#orderModal button.btn-primary")
        )
