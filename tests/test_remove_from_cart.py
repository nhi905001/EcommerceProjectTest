import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


@pytest.mark.cart
class TestRemoveFromCart:
    """
    Test cases for Remove from Cart Functionality
    """
    
    @pytest.mark.smoke
    def test_remove_product_from_cart_page(self, driver):
        """
        Test Case: Thêm một sản phẩm vào giỏ hàng và xóa nó khỏi giỏ hàng
        Steps:
        1. Login
        2. Add a product to cart
        3. Navigate to cart page
        4. Remove the product
        5. Verify cart is empty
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
        
        # Remove product from cart
        cart_page = CartPage(driver)
        cart_page.remove_product_by_name("Sauce Labs Backpack")
        
        # Verify cart is empty
        assert cart_page.is_cart_empty(), "Cart is not empty after removing product"
        assert cart_page.get_cart_badge_count() is None, "Cart badge should not be visible"
    
    def test_verify_cart_badge_updated_after_removal(self, driver):
        """
        Test Case: Xác minh số lượng sản phẩm được cập nhật sau khi xóa
        Steps:
        1. Login
        2. Add multiple products
        3. Remove one product
        4. Verify cart count is updated correctly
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
        
        assert products_page.get_cart_badge_count() == "3"
        
        # Navigate to cart and remove one product
        products_page.click_cart()
        cart_page = CartPage(driver)
        cart_page.remove_product_by_name("Sauce Labs Bike Light")
        
        # Verify cart count updated
        assert cart_page.get_cart_badge_count() == "2", "Cart count not updated after removal"
        assert cart_page.get_cart_items_count() == 2, "Cart items count incorrect"
    
    def test_remove_product_from_products_page(self, driver):
        """
        Test Case: Xóa sản phẩm trực tiếp từ trang danh mục
        Steps:
        1. Login
        2. Add a product to cart
        3. Remove product from products page using Remove button
        4. Verify cart badge is updated
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Add product to cart
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        assert products_page.get_cart_badge_count() == "1"
        
        # Remove product from products page
        products_page.remove_product_from_cart_by_name("sauce-labs-backpack")
        
        # Verify cart badge is gone
        assert products_page.get_cart_badge_count() is None, "Cart badge should be removed"
    
    def test_remove_multiple_products_from_cart(self, driver):
        """
        Test Case: Xóa nhiều sản phẩm khỏi giỏ hàng
        Steps:
        1. Login
        2. Add multiple products
        3. Navigate to cart
        4. Remove all products one by one
        5. Verify cart is empty
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Add multiple products
        products_page = ProductsPage(driver)
        products_to_add = [
            ("sauce-labs-backpack", "Sauce Labs Backpack"),
            ("sauce-labs-bike-light", "Sauce Labs Bike Light"),
            ("sauce-labs-bolt-t-shirt", "Sauce Labs Bolt T-Shirt")
        ]
        
        for product_id, _ in products_to_add:
            products_page.add_product_to_cart_by_name(product_id)
        
        # Navigate to cart
        products_page.click_cart()
        cart_page = CartPage(driver)
        
        # Remove all products
        for _, product_name in products_to_add:
            cart_page.remove_product_by_name(product_name)
        
        # Verify cart is empty
        assert cart_page.is_cart_empty(), "Cart should be empty"
        assert cart_page.get_cart_badge_count() is None, "Cart badge should not be visible"
    
    def test_remove_and_add_same_product(self, driver):
        """
        Test Case: Xóa và thêm lại cùng một sản phẩm
        Steps:
        1. Login
        2. Add a product
        3. Remove it
        4. Add it again
        5. Verify product is in cart
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Add product
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        assert products_page.get_cart_badge_count() == "1"
        
        # Remove product
        products_page.remove_product_from_cart_by_name("sauce-labs-backpack")
        assert products_page.get_cart_badge_count() is None
        
        # Add again
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        assert products_page.get_cart_badge_count() == "1"
        
        # Verify in cart
        products_page.click_cart()
        cart_page = CartPage(driver)
        assert cart_page.is_product_in_cart("Sauce Labs Backpack")

