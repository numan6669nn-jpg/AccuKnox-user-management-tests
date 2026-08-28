from playwright.sync_api import Page, expect


class LoginPage:
    LOGIN_URL = (
        "https://opensource-demo.orangehrmlive.com/"
        "web/index.php/auth/login"
    )

    DASHBOARD_URL = (
        "https://opensource-demo.orangehrmlive.com/"
        "web/index.php/dashboard/index"
    )

    def __init__(self, page: Page):
        self.page = page

        self.username_input = page.get_by_placeholder(
            "Username"
        )

        self.password_input = page.get_by_placeholder(
            "Password"
        )

        self.login_button = page.get_by_role(
            "button",
            name="Login"
        )

    def navigate(self):
        self.page.goto(self.LOGIN_URL)

        expect(
            self.username_input
        ).to_be_visible()

        expect(
            self.password_input
        ).to_be_visible()

    def login(self, username: str, password: str):
        expect(
            self.username_input
        ).to_be_visible()

        self.username_input.fill(username)

        self.password_input.fill(password)

        expect(
            self.login_button
        ).to_be_enabled()

        self.login_button.click()

        # Verify that login actually completed.
        expect(
            self.page
        ).to_have_url(
            self.DASHBOARD_URL,
            timeout=15000
        )

        expect(
            self.page.get_by_role(
                "heading",
                name="Dashboard"
            )
        ).to_be_visible()