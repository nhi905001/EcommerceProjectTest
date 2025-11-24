import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.checkout
class TestCheckout:
    """
    Test cases for Checkout Process
    """
    
    @pytest.mark.smoke
    def test_complete_checkout_process_with_single_product(self, driver):
        """
        Test Case: Hoàn tất quá trình thanh toán thành công với một sản phẩm
        Steps:
        1. Login
        2. Add a product to cart
        3. Go to cart and checkout
        4. Fill checkout information
        5. Verify overview page
        6. Complete order
        7. Verify success message
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Add product to cart
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        
        # Go to cart
        products_page.click_cart()
        
        # Checkout
        cart_page = CartPage(driver)
        cart_page.click_checkout()
        
        # Fill checkout information
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_checkout_info("John", "Doe", "12345")
        checkout_page.click_continue()
        
        # Verify overview page
        assert checkout_page.is_on_overview_page(), "Not on overview page"
        assert "Sauce Labs Backpack" in checkout_page.get_cart_item_names()
        
        # Complete order
        checkout_page.click_finish()
        
        # Verify success
        assert checkout_page.is_order_complete(), "Order not completed successfully"
        assert "Thank you for your order!" in checkout_page.get_complete_header()
    
    def test_complete_checkout_process_with_multiple_products(self, driver):
        """
        Test Case: Hoàn tất quá trình thanh toán với nhiều sản phẩm
        Steps:
        1. Login
        2. Add multiple products to cart
        3. Complete checkout process
        4. Verify all products in overview
        5. Verify order completion
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Add multiple products
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        products_page.add_product_to_cart_by_name("sauce-labs-bike-light")
        products_page.add_product_to_cart_by_name("sauce-labs-bolt-t-shirt")
        
        # Go to cart and checkout
        products_page.click_cart()
        cart_page = CartPage(driver)
        cart_page.click_checkout()
        
        # Fill checkout information
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_checkout_info("Jane", "Smith", "67890")
        checkout_page.click_continue()
        
        # Verify all products in overview
        assert checkout_page.is_on_overview_page()
        overview_items = checkout_page.get_cart_item_names()
        assert "Sauce Labs Backpack" in overview_items
        assert "Sauce Labs Bike Light" in overview_items
        assert "Sauce Labs Bolt T-Shirt" in overview_items
        
        # Complete order
        checkout_page.click_finish()
        assert checkout_page.is_order_complete()
    
    def test_verify_price_calculation_on_overview_page(self, driver):
        """
        Test Case: Kiểm tra trang tổng quan hiển thị đúng sản phẩm và tổng tiền
        Steps:
        1. Login
        2. Add products with known prices
        3. Proceed to checkout
        4. Verify subtotal, tax, and total on overview page
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Add products
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        products_page.add_product_to_cart_by_name("sauce-labs-bike-light")
        
        # Proceed to checkout
        products_page.click_cart()
        cart_page = CartPage(driver)
        cart_page.click_checkout()
        
        # Fill information and continue
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_checkout_info("Test", "User", "11111")
        checkout_page.click_continue()
        
        # Verify price calculations
        subtotal = checkout_page.get_subtotal()
        tax = checkout_page.get_tax()
        total = checkout_page.get_total()
        
        # Verify total = subtotal + tax (with small tolerance for floating point)
        expected_total = subtotal + tax
        assert abs(total - expected_total) < 0.01, f"Total {total} != Subtotal {subtotal} + Tax {tax}"
    
    def test_checkout_with_empty_first_name(self, driver):
        """
        Test Case: Kiểm thử với First Name bị bỏ trống
        Steps:
        1. Login and add product
        2. Proceed to checkout
        3. Leave first name empty
        4. Verify error message
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login and add product
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        products_page.click_cart()
        
        # Checkout
        cart_page = CartPage(driver)
        cart_page.click_checkout()
        
        # Leave first name empty
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_checkout_info("", "Doe", "12345")
        checkout_page.click_continue()
        
        # Verify error
        assert checkout_page.is_error_displayed(), "Error message not displayed"
        assert "First Name is required" in checkout_page.get_error_message()
    
    def test_checkout_with_empty_last_name(self, driver):
        """
        Test Case: Kiểm thử với Last Name bị bỏ trống
        Steps:
        1. Login and add product
        2. Proceed to checkout
        3. Leave last name empty
        4. Verify error message
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login and add product
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        products_page.click_cart()
        
        # Checkout
        cart_page = CartPage(driver)
        cart_page.click_checkout()
        
        # Leave last name empty
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_checkout_info("John", "", "12345")
        checkout_page.click_continue()
        
        # Verify error
        assert checkout_page.is_error_displayed(), "Error message not displayed"
        assert "Last Name is required" in checkout_page.get_error_message()
    
    def test_checkout_with_empty_postal_code(self, driver):
        """
        Test Case: Kiểm thử với Postal Code bị bỏ trống
        Steps:
        1. Login and add product
        2. Proceed to checkout
        3. Leave postal code empty
        4. Verify error message
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login and add product
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        products_page.click_cart()
        
        # Checkout
        cart_page = CartPage(driver)
        cart_page.click_checkout()
        
        # Leave postal code empty
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_checkout_info("John", "Doe", "")
        checkout_page.click_continue()
        
        # Verify error
        assert checkout_page.is_error_displayed(), "Error message not displayed"
        assert "Postal Code is required" in checkout_page.get_error_message()
    
    def test_checkout_with_all_fields_empty(self, driver):
        """
        Test Case: Kiểm thử với tất cả các trường bị bỏ trống
        Steps:
        1. Login and add product
        2. Proceed to checkout
        3. Leave all fields empty
        4. Verify error message
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login and add product
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        products_page.click_cart()
        
        # Checkout
        cart_page = CartPage(driver)
        cart_page.click_checkout()
        
        # Leave all fields empty
        checkout_page = CheckoutPage(driver)
        checkout_page.click_continue()
        
        # Verify error
        assert checkout_page.is_error_displayed(), "Error message not displayed"
        assert "First Name is required" in checkout_page.get_error_message()
    
    def test_cancel_checkout_from_step_one(self, driver):
        """
        Test Case: Hủy bỏ quá trình checkout từ bước 1
        Steps:
        1. Login and add product
        2. Proceed to checkout
        3. Click cancel button
        4. Verify returned to cart page
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login and add product
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        products_page.click_cart()
        
        # Checkout
        cart_page = CartPage(driver)
        cart_page.click_checkout()
        
        # Cancel
        checkout_page = CheckoutPage(driver)
        checkout_page.click_cancel()
        
        # Verify back on cart page
        assert cart_page.is_on_cart_page(), "Not returned to cart page after cancel"
    
    def test_back_to_products_after_order_completion(self, driver):
        """
        Test Case: Quay lại trang sản phẩm sau khi hoàn tất đơn hàng
        Steps:
        1. Complete a full checkout
        2. Click back to products button
        3. Verify on products page
        4. Verify cart is empty
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Add product and complete checkout
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        products_page.click_cart()
        
        cart_page = CartPage(driver)
        cart_page.click_checkout()
        
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_checkout_info("John", "Doe", "12345")
        checkout_page.click_continue()
        checkout_page.click_finish()
        
        # Back to products
        checkout_page.click_back_home()
        
        # Verify on products page and cart is empty
        assert products_page.is_on_products_page(), "Not on products page"
        assert products_page.get_cart_badge_count() is None, "Cart should be empty after order completion"

