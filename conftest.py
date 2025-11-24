import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope="function")
def driver():
    """
    Setup and teardown for Selenium WebDriver (Chrome)
    Selenium Manager will automatically download and manage ChromeDriver
    
    Note: Chrome works better with Selenium Manager on most networks
    """
    chrome_options = Options()
    
    # Uncomment the line below to run tests in headless mode
    # chrome_options.add_argument("--headless")
    
    # Browser window settings
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--disable-popup-blocking")
    
    # Disable password manager and save password prompts
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
    chrome_options.add_experimental_option("useAutomationExtension", False)
    
    # Disable infobars, popups, and overlays
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-save-password-bubble")  # Tắt popup lưu mật khẩu
    
    # Disable password save prompts, breach warnings, and all overlays
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.default_content_setting_values.notifications": 2,
        "profile.default_content_setting_values.popups": 2,
        "autofill.profile_enabled": False,
        "profile.default_content_settings.popups": 0,
        "profile.password_manager_leak_detection": False
    }
    chrome_options.add_experimental_option("prefs", prefs)
    
    # Initialize the driver - Selenium Manager handles ChromeDriver automatically
    driver = webdriver.Chrome(options=chrome_options)
    
    # Increase implicit wait to handle slower responses
    driver.implicitly_wait(20)
    
    yield driver
    
    # Cleanup
    driver.quit()


@pytest.fixture(scope="function")
def login_as_standard_user(driver):
    """
    Login fixture that logs in as standard_user
    """
    from pages.login_page import LoginPage
    
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")
    
    return driver

