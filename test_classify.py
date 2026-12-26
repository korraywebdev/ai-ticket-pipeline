import os, unittest
os.environ.setdefault("GCP_PROJECT_ID", "test-project")
from classify import validate

class TestValidate(unittest.TestCase):
    def test_valid(self):
        result = validate({"category": "Billing", "priority": "High"})
        self.assertEqual(result["status"], "OK")

    def test_unknown_category(self):
        result = validate({"category": "Refund", "priority": "High"})
        self.assertEqual(result["status"], "NEEDS_REVIEW")

    def test_empty(self):
        self.assertEqual(validate({})["status"], "NEEDS_REVIEW")

if __name__ == "__main__":
    unittest.main()
