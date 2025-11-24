import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


@pytest.mark.cart
class TestAddToCart:
    """
    Test cases for Add to Cart Functionality
    """
    
    @pytest.mark.smoke
    def test_add_single_product_to_cart_from_products_page(self, driver):
        """
        Test Case: Thêm một sản phẩm từ trang danh mục vào giỏ hàng
        Steps:
        1. Login
        2. Add a product to cart
        3. Verify cart badge count is updated
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Add product to cart
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        
        # Verify cart badge count
        cart_count = products_page.get_cart_badge_count()
        assert cart_count == "1", f"Expected cart count 1, but got {cart_count}"
    
    def test_verify_cart_badge_count_after_adding_product(self, driver):
        """
        Test Case: Xác minh số lượng sản phẩm trên biểu tượng giỏ hàng
        Steps:
        1. Login
        2. Add multiple products
        3. Verify cart badge shows correct count
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Add first product
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        assert products_page.get_cart_badge_count() == "1"
        
        # Add second product
        products_page.add_product_to_cart_by_name("sauce-labs-bike-light")
        assert products_page.get_cart_badge_count() == "2"
        
        # Add third product
        products_page.add_product_to_cart_by_name("sauce-labs-bolt-t-shirt")
        assert products_page.get_cart_badge_count() == "3"
    
    def test_verify_product_appears_in_cart_page(self, driver):
        """
        Test Case: Kiểm tra sản phẩm vừa thêm có hiển thị trong trang giỏ hàng không
        Steps:
        1. Login
        2. Add a product to cart
        3. Navigate to cart page
        4. Verify product is displayed in cart
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Add product to cart
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        
        # Navigate to cart
        products_page.click_cart()
        
        # Verify product in cart
        cart_page = CartPage(driver)
        assert cart_page.is_on_cart_page(), "Not on cart page"
        assert cart_page.is_product_in_cart("Sauce Labs Backpack"), "Product not found in cart"
    
    def test_add_multiple_different_products(self, driver):
        """
        Test Case: Thêm nhiều sản phẩm khác nhau
        Steps:
        1. Login
        2. Add multiple different products
        3. Navigate to cart page
        4. Verify all products are in cart
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Add multiple products
        products_page = ProductsPage(driver)
        products_to_add = [
            "sauce-labs-backpack",
            "sauce-labs-bike-light",
            "sauce-labs-bolt-t-shirt",
            "sauce-labs-fleece-jacket"
        ]
        
        expected_names = [
            "Sauce Labs Backpack",
            "Sauce Labs Bike Light",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Fleece Jacket"
        ]
        
        for product in products_to_add:
            products_page.add_product_to_cart_by_name(product)
        
        # Verify cart count
        assert products_page.get_cart_badge_count() == str(len(products_to_add))
        
        # Navigate to cart
        products_page.click_cart()
        
        # Verify all products in cart
        cart_page = CartPage(driver)
        cart_items = cart_page.get_cart_item_names()
        assert len(cart_items) == len(expected_names), f"Expected {len(expected_names)} items, got {len(cart_items)}"
        
        for product_name in expected_names:
            assert product_name in cart_items, f"{product_name} not found in cart"
    
    def test_add_all_products_to_cart(self, driver):
        """
        Test Case: Thêm tất cả sản phẩm vào giỏ hàng
        Steps:
        1. Login
        2. Add all products to cart
        3. Verify cart badge shows correct count
        4. Verify all products in cart page
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Get all product names first
        products_page = ProductsPage(driver)
        all_products = products_page.get_all_product_names()
        
        # Add all products to cart
        all_product_ids = [
            "sauce-labs-backpack",
            "sauce-labs-bike-light",
            "sauce-labs-bolt-t-shirt",
            "sauce-labs-fleece-jacket",
            "sauce-labs-onesie",
            "test.allthethings()-t-shirt-(red)"
        ]
        
        for product_id in all_product_ids:
            products_page.add_product_to_cart_by_name(product_id)
        
        # Verify cart count
        cart_count = products_page.get_cart_badge_count()
        assert cart_count == str(len(all_product_ids)), f"Expected {len(all_product_ids)}, got {cart_count}"
        
        # Navigate to cart and verify
        products_page.click_cart()
        cart_page = CartPage(driver)
        assert cart_page.get_cart_items_count() == len(all_product_ids)

