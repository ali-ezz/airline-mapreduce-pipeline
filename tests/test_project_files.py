import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    ".gitignore",
    "requirements.txt",
    ".env.example",
]

class TestProjectFiles(unittest.TestCase):
    def test_required_files_exist(self):
        for filename in REQUIRED_FILES:
            path = os.path.join(ROOT, filename)
            self.assertTrue(os.path.isfile(path), f"Required file missing: {filename}")

if __name__ == "__main__":
    unittest.main()
