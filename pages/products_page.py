from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class ProductsPage(BasePage):
    """
    Page Object for Products/Inventory Page
    """
    
    # Locators
    TITLE = (By.CLASS_NAME, "title")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    INVENTORY_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    INVENTORY_ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "button[id^='add-to-cart']")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "button[id^='remove']")
    BURGER_MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def get_page_title(self):
        """Get page title text"""
        return self.get_text(self.TITLE)
    
    def is_on_products_page(self):
        """Verify user is on products page"""
        return self.get_page_title() == "Products"
    
    def get_cart_badge_count(self):
        """Get cart badge count"""
        try:
            return self.get_text(self.CART_BADGE)
        except:
            return None
    
    def click_cart(self):
        """Click on cart icon"""
        self.click(self.CART_LINK)
    
    def add_product_to_cart_by_name(self, product_name):
        """Add a specific product to cart by name"""
        # Convert product name to button ID format
        product_id = product_name.lower().replace(" ", "-")
        add_button = (By.ID, f"add-to-cart-{product_id}")
        self.click(add_button)
    
    def remove_product_from_cart_by_name(self, product_name):
        """Remove a specific product from cart by name"""
        product_id = product_name.lower().replace(" ", "-")
        remove_button = (By.ID, f"remove-{product_id}")
        self.click(remove_button)
    
    def is_remove_button_displayed(self, product_name):
        """Check if remove button is displayed for a product"""
        product_id = product_name.lower().replace(" ", "-")
        remove_button = (By.ID, f"remove-{product_id}")
        return self.is_element_visible(remove_button)
    
    def get_all_product_names(self):
        """Get all product names"""
        elements = self.find_elements(self.INVENTORY_ITEM_NAMES)
        return [elem.text for elem in elements]
    
    def get_all_product_prices(self):
        """Get all product prices as float values"""
        elements = self.find_elements(self.INVENTORY_ITEM_PRICES)
        # Remove '$' and convert to float
        return [float(elem.text.replace('$', '')) for elem in elements]
    
    def select_sort_option(self, option_value):
        """
        Select sorting option
        Options: 'az' (A-Z), 'za' (Z-A), 'lohi' (Low to High), 'hilo' (High to Low)
        """
        dropdown_element = self.find_element(self.SORT_DROPDOWN)
        select = Select(dropdown_element)
        select.select_by_value(option_value)
    
    def logout(self):
        """Logout from the application"""
        self.click(self.BURGER_MENU)
        self.click(self.LOGOUT_LINK)

