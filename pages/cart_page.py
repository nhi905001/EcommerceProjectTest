from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    """
    Page Object for Cart Page
    """
    
    # Locators
    TITLE = (By.CLASS_NAME, "title")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "button[id^='remove']")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def get_page_title(self):
        """Get page title text"""
        return self.get_text(self.TITLE)
    
    def is_on_cart_page(self):
        """Verify user is on cart page"""
        return self.get_page_title() == "Your Cart"
    
    def get_cart_items_count(self):
        """Get number of items in cart"""
        return len(self.find_elements(self.CART_ITEMS))
    
    def get_cart_item_names(self):
        """Get all product names in cart"""
        elements = self.find_elements(self.CART_ITEM_NAMES)
        return [elem.text for elem in elements]
    
    def is_product_in_cart(self, product_name):
        """Check if a specific product is in cart"""
        return product_name in self.get_cart_item_names()
    
    def remove_product_by_name(self, product_name):
        """Remove a product from cart by name"""
        product_id = product_name.lower().replace(" ", "-")
        remove_button = (By.ID, f"remove-{product_id}")
        self.click(remove_button)
    
    def is_cart_empty(self):
        """Check if cart is empty"""
        return self.get_cart_items_count() == 0
    
    def click_continue_shopping(self):
        """Click continue shopping button"""
        self.click(self.CONTINUE_SHOPPING_BUTTON)
    
    def click_checkout(self):
        """Click checkout button"""
        self.click(self.CHECKOUT_BUTTON)
    
    def get_cart_badge_count(self):
        """Get cart badge count"""
        try:
            return self.get_text(self.CART_BADGE)
        except:
            return None

