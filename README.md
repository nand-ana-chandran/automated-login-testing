# MakeMyTrip Automated Login Testing Tool

A Python Selenium project to automate testing of the MakeMyTrip login functionality.

## Features
- **Automated Login Scenarios**: Covers valid login, invalid password, invalid email format, empty fields, and forgot password flow.
- **Excel Reporting**: Automatically generates an Excel report (`.xlsx`) in the `reports/` folder containing the Test Case ID, Description, Expected Result, Actual Result, Status, and Timestamp.
- **Automatic Screenshots**: Automatically takes screenshots when a test case fails and saves them to the `screenshots/` folder.

## Tools Used
- **Python**: Core programming language.
- **Selenium WebDriver**: Browser automation tool.
- **OpenPyXL**: Excel file reading and writing.

## Prerequisites
- Python 3.8+ installed.
- Google Chrome installed.

## Installation & Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the test script:**
   ```bash
   python test_cases/test_makemytrip_login.py
   ```

## Folder Structure
- `test_cases/` - Contains the primary Selenium automation scripts.
- `utils/` - Contains helper classes, like the Excel reporter.
- `reports/` - Auto-generated folder where Excel reports are saved.
- `screenshots/` - Auto-generated folder where failure screenshots are saved.

## Sample Output

**Console output:**
```
Running TC01: Valid Login Attempt...
  -> PASS: Proceeded to next step (OTP/Password screen)
Running TC02: Invalid Password...
  -> FAIL: Saved screenshot at ...\screenshots\TC02_failed_20260508_120000.png
     Reason: Message:
...
======================================
Testing complete. Report generated at: ...\reports\TestReport_20260508_120000.xlsx
======================================
```

**Excel Output:**
The generated Excel file contains formatted headers with the exact result statuses, including timestamps indicating exactly when the test finished.

## Important Note
MakeMyTrip heavily employs anti-bot measures (like Captchas or OTPs) and frequently changes its HTML DOM structure. The script will attempt to run the specified cases, but if locators (IDs, Classes) have changed on the live MakeMyTrip site, tests will intentionally fail, and screenshots will be saved to demonstrate the screenshot and error-reporting functionality working as designed.
