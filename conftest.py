import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from datetime import datetime
import os


# --- Part 1: Hook for Screenshot on Failure & Report Integration ---

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Pytest hook to capture test results.
    If a test fails, it captures a screenshot and attaches it to the HTML report.
    """
    # Execute the test and get the outcome
    outcome = yield
    rep = outcome.get_result()

    # We only act if the test FAILED during the execution phase ('call')
    if rep.when == "call" and rep.failed:
        # Retrieve the driver instance from the test fixtures
        driver_desktop = item.funcargs.get('driver_desktop')
        driver_mobile = item.funcargs.get('driver_mobile')

        # Select the active driver
        driver = driver_desktop or driver_mobile

        if driver:
            # Create a unique filename with a timestamp
            timestamp = datetime.now().strftime("%H-%M-%S")
            file_name = f"screenshots/{item.name}_{timestamp}.png"

            # Ensure the directory exists
            os.makedirs("screenshots", exist_ok=True)

            # Capture the screenshot
            driver.save_screenshot(file_name)
            print(f"\n[Screenshot] Saved to {file_name}")

            # --- Attach to HTML Report ---
            # This requires the 'pytest-html' plugin.
            # It appends the screenshot image to the report table.
            if hasattr(rep, "extras"):
                from pytest_html import extras
                rep.extras.append(extras.image(file_name))


# --- Part 2: Driver Fixtures ---

@pytest.fixture(scope="function")
def driver_desktop():
    """Setup Chrome Driver for Desktop View"""
    options = Options()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless") # Uncomment for headless execution used in CI/CD

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)

    yield driver

    # Teardown: Close the browser after test finishes
    driver.quit()


@pytest.fixture(scope="function")
def driver_mobile():
    """Setup Chrome Driver for Mobile Emulation (iPhone XR)"""
    mobile_emulation = {"deviceName": "iPhone XR"}
    options = Options()
    options.add_experimental_option("mobileEmulation", mobile_emulation)

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)

    yield driver

    driver.quit()


@pytest.fixture(scope="session")
def test_data_file(tmp_path_factory):
    """Creates a dummy file for upload simulation"""
    file_path = tmp_path_factory.mktemp("data") / "id_mock.jpg"
    file_path.write_text("dummy content")
    return str(file_path)