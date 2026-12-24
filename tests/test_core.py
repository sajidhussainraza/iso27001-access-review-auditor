import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import unittest
from iso27001_access_review.core import analyze, audit_account

class TestAccessReview(unittest.TestCase):
    def test_dormant_privileged(self):
        a = audit_account({"username":"x","privileged":True,"enabled":True,"last_login_days_ago":120,"manager":"m","review_decision":"approved"})
        self.assertIn("dormant_privileged_access", a["issues"])
        self.assertEqual(a["recommended_action"], "revoke_or_justify")
    def test_clean_account(self):
        a = audit_account({"username":"x","privileged":False,"enabled":True,"last_login_days_ago":1,"manager":"m","review_decision":"approved"})
        self.assertEqual(a["issues"], [])
        self.assertEqual(a["recommended_action"], "keep")
    def test_analyze_counts(self):
        r = analyze({"accounts":[
            {"username":"a","privileged":False,"enabled":True,"last_login_days_ago":200,"manager":"","review_decision":"pending"},
            {"username":"b","privileged":False,"enabled":True,"last_login_days_ago":1,"manager":"m","review_decision":"approved"}]})
        self.assertEqual(r["orphan_accounts"], ["a"])
        self.assertEqual(r["clean"], 1)
if __name__ == "__main__":
    unittest.main()
