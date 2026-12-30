import pytest
from playwright.sync_api import expect

from framework.pages.contact_page import ContactPage

pytestmark = pytest.mark.ui


def test_contact_requires_first_name_and_email(contact_page: ContactPage) -> None:
    contact_page.open()

    contact_page.submit()

    expect(contact_page.first_name_error).to_have_text("Le prénom est requis")
    expect(contact_page.email_error).to_have_text("L'email est requis")
