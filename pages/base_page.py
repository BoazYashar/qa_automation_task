from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """
    Base class containing common methods for all pages.
    Encapsulates Selenium logic to keep tests clean.
    """

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find(self, locator):
        """Waits for an element to be visible and returns it."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        """Waits for an element to be clickable and clicks it."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def send_keys(self, locator, text):
        """Clears the field and sends text keys."""
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def upload_file(self, locator, file_path):
        """
        Handles file upload inputs.
        Note: We define this separately because file inputs are often hidden
        and do not require 'clicking'.
        """
        # Find element present in DOM (even if not visible)
        element = self.driver.find_element(*locator)
        element.send_keys(file_path)

    def get_text(self, locator):
        """Returns the text of an element."""
        return self.find(locator).text