"""
selenium_login.py
=================
Task 2 — Python Selenium Automation Script

Purpose:
    Automates the login page of the Laravel application running locally.
    Navigates to the login page, fills in randomly generated credentials,
    and submits the form.

Target Application:
    URL: http://127.0.0.1:8000/login
    Framework: Laravel 10 (Blade template)

Prerequisites:
    pip install selenium webdriver-manager

Usage:
    python selenium_login.py

Author: Internship Assignment — Task 2
"""

import random
import string
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


# ─────────────────────────────────────────────────────────────────────────────
# CONFIGURATION
# ─────────────────────────────────────────────────────────────────────────────

LOGIN_URL = "http://127.0.0.1:8000/login"

# HTML element IDs / selectors (identified from login.blade.php)
EMAIL_FIELD_ID      = "email"               # <input id="email" name="email_address">
PASSWORD_FIELD_ID   = "password"            # <input id="password" name="password">
SUBMIT_BUTTON_CSS   = "button[type='submit']"  # <button type="submit">Login</button>

# Explicit wait timeout (seconds)
WAIT_TIMEOUT = 10


# ─────────────────────────────────────────────────────────────────────────────
# HELPER FUNCTIONS
# ─────────────────────────────────────────────────────────────────────────────

def generate_random_email(length: int = 8) -> str:
    """
    Generate a random email address.
    Example output: xkqtanrb@testmail.com
    """
    username = ''.join(random.choices(string.ascii_lowercase, k=length))
    domain   = random.choice(["testmail.com", "example.com", "randtest.org"])
    return f"{username}@{domain}"


def generate_random_password(length: int = 12) -> str:
    """
    Generate a random password containing letters and digits.
    Example output: aZ3kP9mQrT1x
    """
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))


# ─────────────────────────────────────────────────────────────────────────────
# MAIN AUTOMATION FUNCTION
# ─────────────────────────────────────────────────────────────────────────────

def run_login_automation():
    """
    Main function that drives the Selenium automation.
    Steps:
        1. Initialize Chrome WebDriver
        2. Navigate to the login page
        3. Wait for the login form to be ready
        4. Generate random credentials
        5. Fill in the email field
        6. Fill in the password field
        7. Click the submit button
        8. Wait briefly to observe the result
        9. Print the outcome
        10. Close the browser (in finally block — always runs)
    """

    # ── Generate credentials before opening browser ───────────────────────
    random_email    = generate_random_email()
    random_password = generate_random_password()

    print("=" * 60)
    print("  Laravel Login Page — Selenium Automation (Task 2)")
    print("=" * 60)
    print(f"  Target URL     : {LOGIN_URL}")
    print(f"  Random Email   : {random_email}")
    print(f"  Random Password: {random_password}")
    print("=" * 60)

    # ── Initialise WebDriver ───────────────────────────────────────────────
    print("\n[1] Initialising Chrome WebDriver...")
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")           # Open maximised for clear view
    options.add_argument("--disable-notifications")     # Suppress browser notifications
    # options.add_argument("--headless")                # Uncomment to run without GUI

    # webdriver-manager automatically downloads the correct ChromeDriver version
    service = Service(ChromeDriverManager().install())
    driver  = webdriver.Chrome(service=service, options=options)

    # Use explicit waits — more reliable than time.sleep()
    wait = WebDriverWait(driver, WAIT_TIMEOUT)

    try:
        # ── Step 1: Navigate to login page ────────────────────────────────
        print(f"\n[2] Navigating to: {LOGIN_URL}")
        driver.get(LOGIN_URL)

        # ── Step 2: Wait for email field to appear ────────────────────────
        print(f"\n[3] Waiting for login form (id=formAuthentication)...")
        email_field = wait.until(
            EC.presence_of_element_located((By.ID, EMAIL_FIELD_ID))
        )
        print("    Login form is ready.")

        # ── Step 3: Fill in email ─────────────────────────────────────────
        print(f"\n[4] Filling email field with: {random_email}")
        email_field.clear()
        email_field.send_keys(random_email)

        # ── Step 4: Fill in password ──────────────────────────────────────
        print(f"\n[5] Filling password field with: {random_password}")
        password_field = wait.until(
            EC.presence_of_element_located((By.ID, PASSWORD_FIELD_ID))
        )
        password_field.clear()
        password_field.send_keys(random_password)

        # ── Step 5: Click the submit button ──────────────────────────────
        print("\n[6] Clicking the Login button...")
        submit_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, SUBMIT_BUTTON_CSS))
        )
        submit_button.click()

        # ── Step 6: Observe the result ───────────────────────────────────
        print("\n[7] Waiting 3 seconds to observe the result...")
        time.sleep(3)

        # Check what page we're on after submission
        current_url  = driver.current_url
        page_title   = driver.title
        page_source  = driver.page_source

        print(f"\n    Current URL  : {current_url}")
        print(f"    Page title   : {page_title}")

        # Evaluate what happened after form submission
        if "login" in current_url:
            print("\n    RESULT: Form submitted — login failed (expected with random credentials).")
            print("    The page stayed on /login, which means the server processed the request.")
        else:
            print("\n    RESULT: Login succeeded — redirected away from login page.")

        # Verify the form was actually filled (check the login error message)
        if "invalid" in page_source.lower() or "error" in page_source.lower() or "wrong" in page_source.lower():
            print("    Server responded with a login error message (confirms form was submitted).")

        print("\n[OK] Automation completed successfully.")

    except Exception as e:
        print(f"\n[ERROR] An error occurred during automation: {e}")
        raise

    finally:
        # ── Always close the browser ──────────────────────────────────────
        print("\n[8] Closing the browser...")
        driver.quit()
        print("    Browser closed.")
        print("\n" + "=" * 60)
        print("  Task 2 — Selenium Script finished.")
        print("=" * 60)


# ─────────────────────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    run_login_automation()
