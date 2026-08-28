from playwright.sync_api import Page, expect


class AdminPage:
    ADMIN_URL = (
        "https://opensource-demo.orangehrmlive.com/"
        "web/index.php/admin/viewAdminModule"
    )

    SYSTEM_USERS_URL = (
        "https://opensource-demo.orangehrmlive.com/"
        "web/index.php/admin/viewSystemUsers"
    )

    def __init__(self, page: Page):
        self.page = page

        self.admin_menu = page.get_by_role(
            "link",
            name="Admin"
        )

        self.system_users = page.get_by_text(
            "System Users",
            exact=True
        )

        self.add_button = page.get_by_role(
            "button",
            name="Add"
        )

        self.search_button = page.get_by_role(
            "button",
            name="Search"
        )

        self.save_button = page.get_by_role(
            "button",
            name="Save"
        )

    def open_admin(self):
        self.page.goto(self.ADMIN_URL)

        expect(
            self.system_users
        ).to_be_visible(timeout=10000)

    def open_system_users(self):
        self.page.goto(self.SYSTEM_USERS_URL)

        expect(
            self.system_users
        ).to_be_visible(timeout=10000)

    def open_add_user(self):
        self.open_system_users()

        self.add_button.click()

        expect(
            self.page.get_by_text(
                "Add User",
                exact=True
            )
        ).to_be_visible(timeout=10000)

    def select_user_role(self, role: str):
        role_dropdown = (
            self.page.locator(".oxd-form-row")
            .filter(has_text="User Role")
            .locator(".oxd-select-text")
            .first
        )

        expect(
            role_dropdown
        ).to_be_visible()

        role_dropdown.click()

        option = self.page.get_by_text(
            role,
            exact=True
        ).last

        expect(
            option
        ).to_be_visible()

        option.click()

    def select_employee(self, employee: str):
        employee_input = self.page.get_by_placeholder(
            "Type for hints..."
        ).first

        expect(
            employee_input
        ).to_be_visible()

        employee_input.fill(employee)

        suggestion = self.page.get_by_text(
            employee,
            exact=True
        ).last

        expect(
            suggestion
        ).to_be_visible(timeout=10000)

        suggestion.click()

    def select_status(self, status: str):
        status_dropdown = (
            self.page.locator(".oxd-form-row")
            .filter(has_text="Status")
            .locator(".oxd-select-text")
            .last
        )

        expect(
            status_dropdown
        ).to_be_visible()

        status_dropdown.click()

        option = self.page.get_by_text(
            status,
            exact=True
        ).last

        expect(
            option
        ).to_be_visible()

        option.click()

    def enter_username(self, username: str):
        username_input = (
            self.page.locator(".oxd-form-row")
            .filter(has_text="Username")
            .locator("input")
            .last
        )

        expect(
            username_input
        ).to_be_visible()

        username_input.fill(username)

    def enter_password(self, password: str):
        password_fields = self.page.locator(
            "input[type='password']"
        )

        expect(
            password_fields
        ).to_have_count(2)

        password_fields.nth(0).fill(password)
        password_fields.nth(1).fill(password)

    def save(self):
        expect(
            self.save_button
        ).to_be_visible()

        self.save_button.click()

        # OrangeHRM is a SPA. Wait for the actual
        # save confirmation instead of domcontentloaded.
        success_message = self.page.locator(
            ".oxd-toast-content"
        ).filter(
            has_text="Successfully Saved"
        )

        expect(
            success_message
        ).to_be_visible(timeout=10000)

    def search_user(self, username: str):
        self.open_system_users()

        search_username = (
            self.page.locator(".oxd-form-row")
            .filter(has_text="Username")
            .locator("input")
            .first
        )

        expect(
            search_username
        ).to_be_visible()

        expect(
            self.search_button
        ).to_be_visible()

        search_username.fill(username)

        self.search_button.click()

        row = self.user_row(username)

        no_records = self.page.locator(
            "span",
            has_text="No Records Found"
        ).first

        expect(
            row.or_(no_records)
        ).to_be_visible(timeout=10000)

    def user_row(self, username: str):
        return (
            self.page.locator(".oxd-table-row")
            .filter(has_text=username)
        )

    def user_exists(self, username: str) -> bool:
        return self.user_row(username).count() > 0

    def edit_user(self, username: str):
        row = self.user_row(username)

        expect(
            row
        ).to_be_visible()

        buttons = row.get_by_role("button")

        expect(
            buttons
        ).to_have_count(2)

        # Second button = Edit
        buttons.nth(1).click()

        expect(
            self.page.get_by_text(
                "Edit User",
                exact=True
            )
        ).to_be_visible(timeout=10000)

    def delete_user(self, username: str):
        row = self.user_row(username)

        expect(
            row
        ).to_be_visible()

        buttons = row.get_by_role("button")

        expect(
            buttons
        ).to_have_count(2)

        # First button = Delete
        buttons.nth(0).click()

    def confirm_delete(self):
        confirm_button = self.page.get_by_role(
            "button",
            name="Yes, Delete"
        )

        expect(
            confirm_button
        ).to_be_visible()

        confirm_button.click()

        self.page.wait_for_timeout(1000)

    def verify_user_details(
        self,
        employee: str,
        role: str,
        status: str,
        username: str,
    ):
        row = self.user_row(username)

        expect(
            row
        ).to_be_visible(timeout=10000)

        expect(
            row
        ).to_contain_text(username)

        expect(
            row
        ).to_contain_text(employee)

        expect(
            row
        ).to_contain_text(role)

        expect(
            row
        ).to_contain_text(status)

    def verify_no_records(self):
        no_records = self.page.locator(
            "span",
            has_text="No Records Found"
        ).first

        expect(
            no_records
        ).to_be_visible(timeout=10000)