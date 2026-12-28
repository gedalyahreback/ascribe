import tempfile
import unittest
from pathlib import Path
import server

class LocalTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.old_db = server.DB
        server.DB = Path(self.temp.name) / "test.sqlite3"
    def tearDown(self):
        server.DB = self.old_db
        self.temp.cleanup()
    def test_import_and_match(self):
        contacts, skipped = server.parse_contacts("\ufeffExport notes\nFirst Name,Last Name,URL,Company\nAda,Example,https://linkedin.com/in/example,Synthetic Corp\n")
        self.assertEqual(skipped, 0)
        c = server.connect()
        with c:
            c.execute("INSERT INTO contacts VALUES(?,?,?,?)", contacts[0])
        self.assertTrue(server.matched(c, "Ada Example"))
        self.assertFalse(server.matched(c, "Other Person"))
        c.close()
    def test_search_links(self):
        self.assertEqual(len(server.search_links("technical writer", 14, "israel", "all")), 3)
    def test_url_validation(self):
        self.assertTrue(server.linkedin_url("https://www.linkedin.com/posts/test"))
        self.assertFalse(server.linkedin_url("https://linkedin.com.evil.test/"))
        self.assertFalse(server.safe_url("javascript:alert(1)"))
        self.assertFalse(server.safe_url("https://user:pass@example.test/"))
    def test_csv_formula(self):
        self.assertEqual(server.csv_cell("=2+2"), "'=2+2")
        self.assertEqual(server.csv_cell("Synthetic"), "Synthetic")
    def test_scoring(self):
        self.assertGreater(server.score({"title":"fractional product marketing","snippet":""}),0)
        self.assertEqual(server.score({"title":"fractional product marketing","location":"India"}),0)
if __name__ == "__main__":
    unittest.main()
