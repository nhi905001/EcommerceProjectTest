from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time


class BasePage:
    """
    Base page class that all page objects inherit from
    Contains common methods used across all pages
    """
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)  # Increased from 10 to 20 seconds
    
    def find_element(self, locator):
        """Find a single element"""
        return self.wait.until(EC.presence_of_element_located(locator))
    
    def find_elements(self, locator):
        """Find multiple elements"""
        return self.driver.find_elements(*locator)
    
    def click(self, locator):
        """Click on an element with scroll and fallback to JavaScript click"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        
        # Scroll element into view to avoid overlay issues
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        
        # Small delay to ensure page is stable
        time.sleep(0.3)
        
        try:
            element.click()
        except Exception as e:
            # Fallback to JavaScript click if regular click fails (overlay issues)
            print(f"Regular click failed, using JavaScript click. Error: {e}")
            self.driver.execute_script("arguments[0].click();", element)
        
        # Small delay after click to allow page transition
        time.sleep(0.5)
    
    def input_text(self, locator, text):
        """Input text into an element with scroll to avoid overlays"""
        element = self.find_element(locator)
        
        # Scroll element into view
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator):
        """Get text from an element"""
        element = self.find_element(locator)
        return element.text
    
    def is_element_visible(self, locator):
        """Check if element is visible"""
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False
    
    def get_element_attribute(self, locator, attribute):
        """Get attribute value from an element"""
        element = self.find_element(locator)
        return element.get_attribute(attribute)

