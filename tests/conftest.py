import pytest
from playwright.sync_api import Page

from pages.login_page import LoginPage
from pages.admin_page import AdminPage


TEST_USERNAME = "accuknox_auto_user_20260828"
TEST_PASSWORD = "AccuKnox@123"
TEST_EMPLOYEE = "alex alex"


@pytest.fixture
def logged_in_admin(page: Page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("Admin", "admin123")

    return page


@pytest.fixture
def admin_page(logged_in_admin: Page):
    admin = AdminPage(logged_in_admin)
    admin.open_admin()

    return admin


@pytest.fixture
def test_user(admin_page: AdminPage):
    """
    Ensure the automation test user exists before a test that
    requires an existing user.
    """

    # Check whether the test user already exists.
    search_username = (
        admin_page.page.locator(".oxd-form-row")
        .filter(has_text="Username")
        .locator("input")
        .first
    )

    search_username.fill(TEST_USERNAME)
    admin_page.search_button.click()

    no_records = admin_page.page.get_by_text(
        "No Records Found",
        exact=False
    )

    if no_records.is_visible():
        admin_page.open_add_user()

        admin_page.select_user_role("ESS")
        admin_page.select_employee(TEST_EMPLOYEE)
        admin_page.select_status("Enabled")
        admin_page.enter_username(TEST_USERNAME)
        admin_page.enter_password(TEST_PASSWORD)

        admin_page.save()

    return admin_page