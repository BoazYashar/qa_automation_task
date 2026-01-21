import pytest
from pages.verification_page import VerificationPage
from utils.api_client import ApiClient

# --- UI Tests ---

@pytest.mark.ui
@pytest.mark.desktop
def test_desktop_valid_submission(driver_desktop, test_data_file):
    """Test 1: Valid submission on Desktop"""
    page = VerificationPage(driver_desktop)
    page.load()

    print("\n[Desktop] Filling form...")
    page.fill_form("Boaz Yashar", "boaz@bots.com", "15-05-1990", test_data_file)
    page.submit_form()

    # Verify success
    assert page.is_success_message_displayed(), "Form submission failed on Desktop"


@pytest.mark.ui
@pytest.mark.mobile
def test_mobile_responsive_submission(driver_mobile, test_data_file):
    """Test 2: Valid submission on Mobile"""
    page = VerificationPage(driver_mobile)
    page.load()

    print("\n[Mobile] Filling form on iPhone XR...")
    page.fill_form("Mobile User", "mobile@test.com", "01-01-1995", test_data_file)
    page.submit_form()

    # Verify success
    assert page.is_success_message_displayed(), "Form submission failed on Mobile"


@pytest.mark.ui
def test_validation_underage(driver_desktop):
    """
    Test 3: Validation - User under 18.
    Expectation: The system must show a specific error message class 'error-dob'.
    If the error is NOT displayed, it means the validation failed or the UI is broken.
    """
    page = VerificationPage(driver_desktop)
    page.load()

    print("\n[Validation] Testing underage user...")
    page.fill_form("Kid", "kid@test.com", "01-01-2015")  # 11 years old
    page.submit_form()

    # --- Strict Validation Logic ---
    # 1. We check if the specific error message is displayed.
    is_error_shown = page.is_dob_error_displayed()

    # 2. If 'is_error_shown' is False, the assertion fails with a clear message.
    assert is_error_shown, "FAILED: Expected error message 'error-dob' was NOT found. The user might have been allowed to register."


# --- API Tests ---

@pytest.mark.api
def test_api_verification_flow():
    client = ApiClient()
    response = client.get_user_verification("test@api.com", mock=True)
    assert response.status_code == 200
    assert response.json()["verified"] is True


@pytest.mark.api
def test_api_rules():
    """
    Verifies the validation rules endpoint.
    Checks for:
    1. Minimum age is 18.
    2. The list of required fields matches the requirements.
    """
    client = ApiClient()
    response = client.get_validation_rules(mock=True)

    # 1. Basic Status Check
    assert response.status_code == 200

    data = response.json()

    # 2. Verify Minimum Age
    assert data["min_age"] == 18, "API returned incorrect minimum age"

    # 3. Verify Required Fields
    # We expect these fields to be mandatory
    expected_fields = ["name", "email", "dob", "id_file"]

    # Check if 'required_fields' key exists
    assert "required_fields" in data, "Response is missing 'required_fields' key"

    # Check if the list from API matches our expectation
    # We use 'set' comparison to ignore order (e.g. [a, b] == [b, a])
    assert set(data["required_fields"]) == set(expected_fields), \
        f"Mismatch in required fields! Got: {data['required_fields']}"