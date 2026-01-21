from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class VerificationPage(BasePage):
    """
    Page Object Model for the Customer Verification Page.
    Contains locators and actions specific to this page.
    """

    # --- Locators ---
    # Updated IDs based on your findings
    NAME_INPUT = (By.ID, "name")
    EMAIL_INPUT = (By.ID, "email")
    DOB_INPUT = (By.ID, "dob")
    FILE_INPUT = (By.ID, "idFile")  # [cite: 15]
    SUBMIT_BTN = (By.ID, "submitBtn")
    SUCCESS_MSG = (By.ID, "successView")

    # Specific error locator for underage scenario
    ERROR_DOB = (By.ID, "error-dob")

    # The requested target URL
    URL = "https://benevolent-cheesecake-ecdae7.netlify.app/"

    def load(self):
        """Navigates to the verification page."""
        self.driver.get(self.URL)

    def fill_form(self, name, email, dob, file_path=None):
        """
        [cite_start]Fills out the verification form[cite: 23].
        """
        if name:
            self.send_keys(self.NAME_INPUT, name)
        if email:
            self.send_keys(self.EMAIL_INPUT, email)
        if dob:
            self.send_keys(self.DOB_INPUT, dob)

        if file_path:
            self.upload_file(self.FILE_INPUT, file_path)

    def submit_form(self):
        """Submits the form."""
        self.click(self.SUBMIT_BTN)

    def is_success_message_displayed(self):
        """Verifies if the success message is visible."""
        try:
            return self.find(self.SUCCESS_MSG).is_displayed()
        except:
            return False

    def is_dob_error_displayed(self):
        """
        Checks if the specific DOB error message is visible.
        Returns True if found, False otherwise.
        """
        try:
            # We use 'find' which waits for visibility of the specific error class
            return self.find(self.ERROR_DOB).is_displayed()
        except:
            # If element is not found or not visible, return False (Test will fail)
            return False