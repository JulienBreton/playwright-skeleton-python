from playwright.sync_api import Page

from framework.pages.base_page import BasePage


class ContactPage(BasePage):
    path = "contact"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.submit_button = page.get_by_test_id("contact-submit")
        self.first_name_error = page.get_by_test_id("first-name-error")
        self.email_error = page.get_by_test_id("email-error")

    def submit(self) -> None:
        """Soumet le formulaire tel quel, sans présumer du résultat."""
        self.submit_button.click()
