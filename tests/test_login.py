import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


@pytest.mark.login
class TestLogin:
    """
    Test cases for Login Functionality
    """
    
    @pytest.mark.smoke
    def test_successful_login_with_valid_credentials(self, driver):
        """
        Test Case: Đăng nhập thành công với username và password hợp lệ
        Steps:
        1. Navigate to login page
        2. Enter valid username and password
        3. Click login button
        4. Verify user is redirected to products page
        """
        driver.get("https://www.saucedemo.com/")
        
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        
        products_page = ProductsPage(driver)
        assert products_page.is_on_products_page(), "Failed to login with valid credentials"
    
    def test_login_with_valid_username_invalid_password(self, driver):
        """
        Test Case: Đăng nhập thất bại với username hợp lệ và password không hợp lệ
        Steps:
        1. Navigate to login page
        2. Enter valid username and invalid password
        3. Click login button
        4. Verify error message is displayed
        """
        driver.get("https://www.saucedemo.com/")
        
        login_page = LoginPage(driver)
        login_page.login("standard_user", "wrong_password")
        
        assert login_page.is_error_displayed(), "Error message not displayed"
        error_msg = login_page.get_error_message()
        assert "Username and password do not match" in error_msg, f"Unexpected error message: {error_msg}"
    
    def test_login_with_invalid_username_valid_password(self, driver):
        """
        Test Case: Đăng nhập thất bại với username không hợp lệ và password hợp lệ
        Steps:
        1. Navigate to login page
        2. Enter invalid username and valid password
        3. Click login button
        4. Verify error message is displayed
        """
        driver.get("https://www.saucedemo.com/")
        
        login_page = LoginPage(driver)
        login_page.login("invalid_user", "secret_sauce")
        
        assert login_page.is_error_displayed(), "Error message not displayed"
        error_msg = login_page.get_error_message()
        assert "Username and password do not match" in error_msg, f"Unexpected error message: {error_msg}"
    
    def test_login_with_invalid_username_and_password(self, driver):
        """
        Test Case: Đăng nhập thất bại với cả username và password không hợp lệ
        Steps:
        1. Navigate to login page
        2. Enter invalid username and invalid password
        3. Click login button
        4. Verify error message is displayed
        """
        driver.get("https://www.saucedemo.com/")
        
        login_page = LoginPage(driver)
        login_page.login("invalid_user", "wrong_password")
        
        assert login_page.is_error_displayed(), "Error message not displayed"
        error_msg = login_page.get_error_message()
        assert "Username and password do not match" in error_msg, f"Unexpected error message: {error_msg}"
    
    def test_login_with_empty_username(self, driver):
        """
        Test Case: Đăng nhập với username để trống
        Steps:
        1. Navigate to login page
        2. Leave username empty and enter password
        3. Click login button
        4. Verify error message is displayed
        """
        driver.get("https://www.saucedemo.com/")
        
        login_page = LoginPage(driver)
        login_page.login("", "secret_sauce")
        
        assert login_page.is_error_displayed(), "Error message not displayed"
        error_msg = login_page.get_error_message()
        assert "Username is required" in error_msg, f"Unexpected error message: {error_msg}"
    
    def test_login_with_empty_password(self, driver):
        """
        Test Case: Đăng nhập với password để trống
        Steps:
        1. Navigate to login page
        2. Enter username and leave password empty
        3. Click login button
        4. Verify error message is displayed
        """
        driver.get("https://www.saucedemo.com/")
        
        login_page = LoginPage(driver)
        login_page.login("standard_user", "")
        
        assert login_page.is_error_displayed(), "Error message not displayed"
        error_msg = login_page.get_error_message()
        assert "Password is required" in error_msg, f"Unexpected error message: {error_msg}"
    
    def test_login_with_empty_username_and_password(self, driver):
        """
        Test Case: Đăng nhập với cả username và password để trống
        Steps:
        1. Navigate to login page
        2. Leave both username and password empty
        3. Click login button
        4. Verify error message is displayed
        """
        driver.get("https://www.saucedemo.com/")
        
        login_page = LoginPage(driver)
        login_page.login("", "")
        
        assert login_page.is_error_displayed(), "Error message not displayed"
        error_msg = login_page.get_error_message()
        assert "Username is required" in error_msg, f"Unexpected error message: {error_msg}"
    
    def test_login_with_locked_out_user(self, driver):
        """
        Test Case: Đăng nhập với tài khoản bị khóa
        Steps:
        1. Navigate to login page
        2. Enter locked_out_user credentials
        3. Click login button
        4. Verify error message about locked user is displayed
        """
        driver.get("https://www.saucedemo.com/")
        
        login_page = LoginPage(driver)
        login_page.login("locked_out_user", "secret_sauce")
        
        assert login_page.is_error_displayed(), "Error message not displayed"
        error_msg = login_page.get_error_message()
        assert "locked out" in error_msg.lower(), f"Unexpected error message: {error_msg}"

