import os
import sys
import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# Import the ExcelReporter helper
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)
from utils.excel_reporter import ExcelReporter

# Setup directories for screenshots and reports
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "screenshots")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)

# Initialize reporter
report_file = os.path.join(REPORTS_DIR, f"TestReport_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx")
reporter = ExcelReporter(report_file)

def setup_driver():
    """Initializes and returns the Selenium WebDriver."""
    options = webdriver.ChromeOptions()
    options.add_argument('--start-maximized')
    options.add_argument('--disable-blink-features=AutomationControlled')
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    return driver

def take_screenshot(driver, test_id):
    """Takes a screenshot and saves it to the screenshots folder."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_name = f"{test_id}_failed_{timestamp}.png"
    screenshot_path = os.path.join(SCREENSHOTS_DIR, screenshot_name)
    driver.save_screenshot(screenshot_path)
    return screenshot_path

def run_test(driver, test_id, desc, expected_result, test_func):
    """
    Wrapper to execute a test, handle success/failure, capture screenshots on failure,
    and log results to the Excel report.
    """
    print(f"Running {test_id}: {desc}...")
    try:
        actual_result = test_func(driver)
        reporter.add_result(test_id, desc, expected_result, actual_result, "Pass")
        print(f"  -> PASS: {actual_result}")
    except Exception as e:
        # Catch and report failures, trying to screenshot if the browser is still responsive
        try:
            screenshot_path = take_screenshot(driver, test_id)
        except Exception as ss_e:
            screenshot_path = "Could not take screenshot. Browser disconnected."
            
        error_msg = str(e).split('\n')[0][:100]
        actual_result = f"Failed. Error: {error_msg}"
        reporter.add_result(test_id, desc, expected_result, actual_result, "Fail")
        print(f"  -> FAIL: Saved screenshot at {screenshot_path}")
        print(f"     Reason: {error_msg}")

# ==========================================
# Test Case Implementations
# ==========================================

def navigate_to_login(driver):
    """Helper to navigate to The Internet Herokuapp login page."""
    driver.get("https://the-internet.herokuapp.com/login")
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.ID, "username"))
    )

def tc01_valid_login(driver):
    """Test Case 1: Valid Login Attempt"""
    navigate_to_login(driver)
    
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    success_msg = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "div.flash.success"))
    ).text
    
    # Logout to reset state
    driver.find_element(By.CSS_SELECTOR, "a.button.secondary.radius").click()
    
    return f"Success: {success_msg.splitlines()[0]}"

def tc02_invalid_password(driver):
    """Test Case 2: Invalid Password Attempt"""
    navigate_to_login(driver)
    
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys("WrongPass123!")
    
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    error_msg = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "div.flash.error"))
    ).text
    return f"Error displayed: {error_msg.splitlines()[0]}"

def tc03_invalid_email(driver):
    """Test Case 3: Invalid Username Format"""
    navigate_to_login(driver)
    
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "username").send_keys("invalid_user")
    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    error_msg = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "div.flash.error"))
    ).text
    return f"Error displayed: {error_msg.splitlines()[0]}"

def tc04_empty_fields(driver):
    """Test Case 4: Empty Fields Validation"""
    navigate_to_login(driver)
    
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "password").clear()
    
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    error_msg = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "div.flash.error"))
    ).text
    return f"Validation error shown: {error_msg.splitlines()[0]}"

def tc05_forgot_password(driver):
    """Test Case 5: Forgot Password Link"""
    navigate_to_login(driver)
    
    # This practice page does not have a "Forgot Password" link. 
    # This step is designed to intentionally timeout and fail,
    # demonstrating the automatic screenshot and error reporting.
    forgot_pwd_link = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'forgot')]"))
    )
    forgot_pwd_link.click()
    return "Clicked forgot password successfully"

if __name__ == "__main__":
    driver = setup_driver()
    try:
        run_test(driver, "TC01", "Valid Login Attempt", "Shows success message", tc01_valid_login)
        run_test(driver, "TC02", "Invalid Password", "Shows error message", tc02_invalid_password)
        run_test(driver, "TC03", "Invalid Username Format", "Shows validation error", tc03_invalid_email)
        run_test(driver, "TC04", "Empty Fields", "Shows validation error for empty field", tc04_empty_fields)
        run_test(driver, "TC05", "Forgot Password Link", "Navigates to forgot password flow", tc05_forgot_password)
    finally:
        driver.quit()
        print(f"\n======================================")
        print(f"Testing complete. Report generated at: {report_file}")
        print(f"======================================")
