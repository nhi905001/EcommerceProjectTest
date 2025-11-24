import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


@pytest.mark.sorting
class TestProductSorting:
    """
    Test cases for Product Sorting Functionality
    """
    
    @pytest.mark.smoke
    def test_sort_products_by_name_a_to_z(self, driver):
        """
        Test Case: Chọn sắp xếp theo Tên (A-Z) và xác minh thứ tự
        Steps:
        1. Login
        2. Select sort by Name (A to Z)
        3. Verify products are sorted alphabetically
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Sort by name A-Z (default, but explicitly select it)
        products_page = ProductsPage(driver)
        products_page.select_sort_option("az")
        
        # Get product names
        product_names = products_page.get_all_product_names()
        
        # Verify they are sorted A-Z
        sorted_names = sorted(product_names)
        assert product_names == sorted_names, f"Products not sorted A-Z. Got: {product_names}, Expected: {sorted_names}"
    
    def test_sort_products_by_name_z_to_a(self, driver):
        """
        Test Case: Chọn sắp xếp theo Tên (Z-A) và xác minh thứ tự
        Steps:
        1. Login
        2. Select sort by Name (Z to A)
        3. Verify products are sorted in reverse alphabetical order
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Sort by name Z-A
        products_page = ProductsPage(driver)
        products_page.select_sort_option("za")
        
        # Get product names
        product_names = products_page.get_all_product_names()
        
        # Verify they are sorted Z-A
        sorted_names = sorted(product_names, reverse=True)
        assert product_names == sorted_names, f"Products not sorted Z-A. Got: {product_names}, Expected: {sorted_names}"
    
    @pytest.mark.smoke
    def test_sort_products_by_price_low_to_high(self, driver):
        """
        Test Case: Chọn sắp xếp theo Giá (Thấp-Cao) và xác minh thứ tự
        Steps:
        1. Login
        2. Select sort by Price (Low to High)
        3. Verify products are sorted by price ascending
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Sort by price low to high
        products_page = ProductsPage(driver)
        products_page.select_sort_option("lohi")
        
        # Get product prices
        product_prices = products_page.get_all_product_prices()
        
        # Verify they are sorted low to high
        sorted_prices = sorted(product_prices)
        assert product_prices == sorted_prices, f"Products not sorted by price (low to high). Got: {product_prices}, Expected: {sorted_prices}"
    
    def test_sort_products_by_price_high_to_low(self, driver):
        """
        Test Case: Chọn sắp xếp theo Giá (Cao-Thấp) và xác minh thứ tự
        Steps:
        1. Login
        2. Select sort by Price (High to Low)
        3. Verify products are sorted by price descending
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Sort by price high to low
        products_page = ProductsPage(driver)
        products_page.select_sort_option("hilo")
        
        # Get product prices
        product_prices = products_page.get_all_product_prices()
        
        # Verify they are sorted high to low
        sorted_prices = sorted(product_prices, reverse=True)
        assert product_prices == sorted_prices, f"Products not sorted by price (high to low). Got: {product_prices}, Expected: {sorted_prices}"
    
    def test_sorting_persists_in_cart(self, driver):
        """
        Test Case: Kiểm tra sắp xếp không ảnh hưởng đến giỏ hàng
        Steps:
        1. Login
        2. Add products
        3. Sort products
        4. Verify cart still contains correct products
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        # Add products
        products_page = ProductsPage(driver)
        products_page.add_product_to_cart_by_name("sauce-labs-backpack")
        products_page.add_product_to_cart_by_name("sauce-labs-bike-light")
        
        # Change sorting
        products_page.select_sort_option("hilo")
        
        # Verify cart still has 2 items
        assert products_page.get_cart_badge_count() == "2", "Cart count changed after sorting"
    
    def test_switch_between_different_sorting_options(self, driver):
        """
        Test Case: Chuyển đổi giữa các tùy chọn sắp xếp khác nhau
        Steps:
        1. Login
        2. Apply different sorting options
        3. Verify each sorting works correctly
        """
        driver.get("https://www.saucedemo.com/")
        
        # Login
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        products_page = ProductsPage(driver)
        
        # Test A-Z
        products_page.select_sort_option("az")
        names = products_page.get_all_product_names()
        assert names == sorted(names), "A-Z sorting failed"
        
        # Test Z-A
        products_page.select_sort_option("za")
        names = products_page.get_all_product_names()
        assert names == sorted(names, reverse=True), "Z-A sorting failed"
        
        # Test Low to High
        products_page.select_sort_option("lohi")
        prices = products_page.get_all_product_prices()
        assert prices == sorted(prices), "Low to High sorting failed"
        
        # Test High to Low
        products_page.select_sort_option("hilo")
        prices = products_page.get_all_product_prices()
        assert prices == sorted(prices, reverse=True), "High to Low sorting failed"

