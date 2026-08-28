from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.admin_page import AdminPage


TEST_USERNAME = "accuknox_auto_user_20260828"
TEST_PASSWORD = "AccuKnox@123"

# Existing employee in OrangeHRM
TEST_EMPLOYEE = "Ranga Akunuri"

# Employee autocomplete name
EDITED_EMPLOYEE_SELECTION = "Timothy Lewis Amiano"

# Employee name displayed in the table
EDITED_EMPLOYEE = "Timothy Amiano"


def login_as_admin(page: Page):
    login_page = LoginPage(page)

    login_page.navigate()

    login_page.login(
        "Admin",
        "admin123"
    )


def create_test_user(admin_page: AdminPage):
    """
    Create the automation test user.
    Assumes the user does not currently exist.
    """

    admin_page.open_add_user()

    admin_page.select_user_role("ESS")

    admin_page.select_employee(
        TEST_EMPLOYEE
    )

    admin_page.select_status(
        "Enabled"
    )

    admin_page.enter_username(
        TEST_USERNAME
    )

    admin_page.enter_password(
        TEST_PASSWORD
    )

    admin_page.save()


def ensure_test_user_exists(admin_page: AdminPage):
    """
    Make sure the automation user exists.

    If it already exists, leave it alone.
    If it does not exist, create it.
    """

    admin_page.search_user(
        TEST_USERNAME
    )

    if not admin_page.user_exists(
        TEST_USERNAME
    ):
        create_test_user(
            admin_page
        )

        admin_page.search_user(
            TEST_USERNAME
        )

        expect(
            admin_page.user_row(
                TEST_USERNAME
            )
        ).to_be_visible()


def test_tc001_navigate_to_admin(page: Page):
    login_as_admin(page)

    admin_page = AdminPage(page)

    admin_page.open_admin()

    expect(
        page.get_by_text(
            "System Users",
            exact=True
        )
    ).to_be_visible()


def test_tc002_add_new_user(page: Page):
    login_as_admin(page)

    admin_page = AdminPage(page)

    admin_page.open_admin()

    # If the test user already exists from an earlier run,
    # delete it first.
    admin_page.search_user(
        TEST_USERNAME
    )

    if admin_page.user_exists(
        TEST_USERNAME
    ):
        admin_page.delete_user(
            TEST_USERNAME
        )

        admin_page.confirm_delete()

        admin_page.search_user(
            TEST_USERNAME
        )

    # Create the new user.
    create_test_user(
        admin_page
    )

    # Verify creation.
    admin_page.search_user(
        TEST_USERNAME
    )

    admin_page.verify_user_details(
        employee=TEST_EMPLOYEE,
        role="ESS",
        status="Enabled",
        username=TEST_USERNAME,
    )


def test_tc003_search_newly_created_user(page: Page):
    login_as_admin(page)

    admin_page = AdminPage(page)

    admin_page.open_admin()

    # TC003 must work even when run independently.
    ensure_test_user_exists(
        admin_page
    )

    admin_page.search_user(
        TEST_USERNAME
    )

    admin_page.verify_user_details(
        employee=TEST_EMPLOYEE,
        role="ESS",
        status="Enabled",
        username=TEST_USERNAME,
    )


def test_tc004_edit_user(page: Page):
    login_as_admin(page)

    admin_page = AdminPage(page)

    admin_page.open_admin()

    # Make sure the user exists before editing.
    ensure_test_user_exists(
        admin_page
    )

    admin_page.search_user(
        TEST_USERNAME
    )

    admin_page.edit_user(
        TEST_USERNAME
    )

    # Change role.
    admin_page.select_user_role(
        "Admin"
    )

    # Change employee.
    admin_page.select_employee(
        EDITED_EMPLOYEE_SELECTION
    )

    # Change status.
    admin_page.select_status(
        "Disabled"
    )

    admin_page.save()

    # Verify saved values.
    admin_page.search_user(
        TEST_USERNAME
    )

    admin_page.verify_user_details(
        employee=EDITED_EMPLOYEE,
        role="Admin",
        status="Disabled",
        username=TEST_USERNAME,
    )


def test_tc005_validate_updated_details(page: Page):
    login_as_admin(page)

    admin_page = AdminPage(page)

    admin_page.open_admin()

    # TC005 must also work independently.
    ensure_test_user_exists(
        admin_page
    )

    admin_page.search_user(
        TEST_USERNAME
    )

    row = admin_page.user_row(
        TEST_USERNAME
    )

    expect(
        row
    ).to_be_visible()

    row_text = row.inner_text()

    # If the user has not yet been edited, edit it now.
    if (
        EDITED_EMPLOYEE not in row_text
        or "Admin" not in row_text
        or "Disabled" not in row_text
    ):

        admin_page.edit_user(
            TEST_USERNAME
        )

        admin_page.select_user_role(
            "Admin"
        )

        admin_page.select_employee(
            EDITED_EMPLOYEE_SELECTION
        )

        admin_page.select_status(
            "Disabled"
        )

        admin_page.save()

        admin_page.search_user(
            TEST_USERNAME
        )

    # Final validation.
    admin_page.verify_user_details(
        employee=EDITED_EMPLOYEE,
        role="Admin",
        status="Disabled",
        username=TEST_USERNAME,
    )


def test_tc006_delete_user(page: Page):
    login_as_admin(page)

    admin_page = AdminPage(page)

    admin_page.open_admin()

    # TC006 must have a user to delete.
    ensure_test_user_exists(
        admin_page
    )

    admin_page.search_user(
        TEST_USERNAME
    )

    admin_page.delete_user(
        TEST_USERNAME
    )

    admin_page.confirm_delete()

    # Verify deletion immediately.
    admin_page.search_user(
        TEST_USERNAME
    )

    admin_page.verify_no_records()


def test_tc007_verify_deleted_user(page: Page):
    login_as_admin(page)

    admin_page = AdminPage(page)

    admin_page.open_admin()

    admin_page.search_user(
        TEST_USERNAME
    )

    admin_page.verify_no_records()