import requests
import json


class ApiClient:
    """
    Simulates interaction with the backend API.
    Supports 'mock=True' to return fake data without a real server.
    """

    BASE_URL = "https://api.verifications.com"  # Dummy URL

    def get_user_verification(self, email, mock=False):
        """
        GET /api/user-verification?email={email}
        Returns JSON with user verification status.
        """
        if mock:
            response = requests.models.Response()
            response.status_code = 200
            # Simulating a server response
            response._content = b'{"email": "test@api.com", "verified": true, "status": "active"}'
            return response

        return requests.get(f"{self.BASE_URL}/user-verification", params={"email": email})

    def get_validation_rules(self, mock=False):
        """
        GET /api/validation-rules
        Returns JSON with field validation rules (e.g., min age, required fields).
        """
        if mock:
            response = requests.models.Response()
            response.status_code = 200

            # --- UPDATED MOCK DATA ---
            # We now return both 'min_age' AND 'required_fields' list
            mock_data = {
                "min_age": 18,
                "required_fields": ["name", "email", "dob", "id_file"]
            }
            # Convert dict to JSON bytes
            response._content = json.dumps(mock_data).encode('utf-8')
            return response

        return requests.get(f"{self.BASE_URL}/validation-rules")