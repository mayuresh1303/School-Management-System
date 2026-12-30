import tempfile, unittest
from pathlib import Path
import database
from app import app

class SchoolSystemTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        database.DB_PATH = Path(self.temp.name) / "test.db"
        app.config["TESTING"] = True
        self.client = app.test_client()
    def tearDown(self):
        self.temp.cleanup()
    def test_dashboard(self):
        self.assertEqual(self.client.get("/").status_code, 200)
    def test_student_registration(self):
        response = self.client.post("/students", data={
            "name":"Aarav Patil","class_name":"8th A","roll_no":"8A01"
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Aarav Patil", response.data)

if __name__ == "__main__":
    unittest.main()
