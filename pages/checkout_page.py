from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """
    Page Object for Checkout Pages (Step One, Step Two, Complete)
    """
    
    # Step One Locators
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")
    
    # Step Two (Overview) Locators
    TITLE = (By.CLASS_NAME, "title")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SUBTOTAL_LABEL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX_LABEL = (By.CLASS_NAME, "summary_tax_label")
    TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")
    
    # Complete Locators
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT = (By.CLASS_NAME, "complete-text")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    # Step One Methods
    def enter_first_name(self, first_name):
        """Enter first name"""
        self.input_text(self.FIRST_NAME_INPUT, first_name)
    
    def enter_last_name(self, last_name):
        """Enter last name"""
        self.input_text(self.LAST_NAME_INPUT, last_name)
    
    def enter_postal_code(self, postal_code):
        """Enter postal code"""
        self.input_text(self.POSTAL_CODE_INPUT, postal_code)
    
    def fill_checkout_info(self, first_name, last_name, postal_code):
        """Fill all checkout information"""
        if first_name:
            self.enter_first_name(first_name)
        if last_name:
            self.enter_last_name(last_name)
        if postal_code:
            self.enter_postal_code(postal_code)
    
    def click_continue(self):
        """Click continue button"""
        self.click(self.CONTINUE_BUTTON)
    
    def click_cancel(self):
        """Click cancel button"""
        self.click(self.CANCEL_BUTTON)
    
    def get_error_message(self):
        """Get error message text"""
        return self.get_text(self.ERROR_MESSAGE)
    
    def is_error_displayed(self):
        """Check if error message is displayed"""
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    # Step Two (Overview) Methods
    def get_page_title(self):
        """Get page title text"""
        return self.get_text(self.TITLE)
    
    def is_on_overview_page(self):
        """Verify user is on checkout overview page"""
        return self.get_page_title() == "Checkout: Overview"
    
    def get_cart_item_names(self):
        """Get all product names in overview"""
        elements = self.find_elements(self.CART_ITEM_NAMES)
        return [elem.text for elem in elements]
    
    def get_subtotal(self):
        """Get subtotal value"""
        text = self.get_text(self.SUBTOTAL_LABEL)
        # Extract number from "Item total: $29.99"
        return float(text.split('$')[1])
    
    def get_tax(self):
        """Get tax value"""
        text = self.get_text(self.TAX_LABEL)
        # Extract number from "Tax: $2.40"
        return float(text.split('$')[1])
    
    def get_total(self):
        """Get total value"""
        text = self.get_text(self.TOTAL_LABEL)
        # Extract number from "Total: $32.39"
        return float(text.split('$')[1])
    
    def click_finish(self):
        """Click finish button"""
        self.click(self.FINISH_BUTTON)
    
    # Complete Page Methods
    def get_complete_header(self):
        """Get completion header text"""
        return self.get_text(self.COMPLETE_HEADER)
    
    def get_complete_text(self):
        """Get completion message text"""
        return self.get_text(self.COMPLETE_TEXT)
    
    def is_order_complete(self):
        """Verify order is complete"""
        return self.get_complete_header() == "Thank you for your order!"
    
    def click_back_home(self):
        """Click back to home button"""
        self.click(self.BACK_HOME_BUTTON)

