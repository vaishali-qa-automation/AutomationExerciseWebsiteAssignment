from core.waits import Waits
from models.payment_card import PaymentCard
from models.user import User
from pages.account_information_page import AccountInformationPage
from pages.cart_page import CartPageClass
from pages.checkout_page import CheckoutPageClass
from pages.home_page import HomePageClass
from pages.login_and_signup_page import LoginAndSignUpPageClass
from pages.payment_page import PaymentPageClass


class OrderFlow:
    """End-to-end order journey across pages.

    All pages (and, through them, all components) share one ``Waits`` instance,
    so a single timeout policy applies to the whole flow.
    """

    def __init__(self, driver, waits: Waits | None = None) -> None:
        shared = waits if waits is not None else Waits.create(driver)

        self.home_page = HomePageClass(driver, waits=shared)
        self.cart_page = CartPageClass(driver, waits=shared)
        self.login_page = LoginAndSignUpPageClass(driver, waits=shared)
        self.account_information_page = AccountInformationPage(driver, waits=shared)
        self.checkout_page = CheckoutPageClass(driver, waits=shared)
        self.payment_page = PaymentPageClass(driver, waits=shared)

        # The modal appears on the cart page, so the cart page owns the one instance.
        self.checkout_modal = self.cart_page.checkout_modal

    # Navigation and cart steps
    def open_home_page(self) -> None:
        self.home_page.navigate_to_home_page()

    def add_product_to_cart(self, index: int = 0) -> None:
        """Open the home page and add the featured product at ``index``."""
        self.open_home_page()
        self.home_page.featured.get_tile(index).add_to_cart()

    def view_cart_from_modal(self) -> None:
        self.home_page.cart_modal.click_view_cart()

    def open_cart_from_header(self) -> None:
        self.cart_page.header_component.navigate_to_cart_page()

    def proceed_to_checkout(self) -> None:
        self.cart_page.proceed_to_checkout()

    # Login and registration steps
    def open_login_page(self) -> None:
        self.login_page.header_component.navigate_to_login_page()

    def login(self, user: User) -> None:
        # login_page.login() opens the login page itself.
        self.login_page.login(user.email, user.password)

    def register_user(self, user: User) -> None:
        # enter_signup_details() opens the login page itself; the account
        # form is a separate page, so it has its own page object.
        self.login_page.enter_signup_details(name=user.name, email_address=user.email)
        self.account_information_page.enter_account_information(user)
        self.account_information_page.create_account()

    def get_logged_in_user_name(self) -> str:
        return self.login_page.header_component.get_logged_in_user_name()

    # Order steps
    def place_order_and_pay(self, card: PaymentCard) -> bool:
        self.checkout_page.place_order()
        self.payment_page.enter_card_details(
            card.name, card.number, card.cvc, card.expiry_month, card.expiry_year
        )
        self.payment_page.pay_and_confirm_order()
        return self.payment_page.is_order_placed_successfully()
