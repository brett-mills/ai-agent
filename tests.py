import unittest
from functions.run_python_file import run_python_file

# A more descriptive class name
class TestRunPythonFile(unittest.TestCase):

    def test_run_withNoInput_showsUsage(self):
        """Tests that running with no arguments produces the expected usage/help message."""
        result = run_python_file("calculator", "main.py")
        print(result)
        # Asserts that the script ran successfully AND produced the expected output.
        self.assertIn("Usage: python main.py \"<expression>\"\nExample: python main.py \"3 + 5\"", result)
        self.assertNotIn("Error:", result)

    def test_run_withValidInput_returnsCorrectResult(self):
        """Tests that a simple calculation produces the correct output."""
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        print(result)
        # This is a very strong assertion. It proves the script is working correctly.
        self.assertIn("STDOUT:\n┌─────────┐\n│  3 + 5  │\n│         │\n│  =      │\n│         │\n│  8      │\n└─────────┘", result)

    def test_run_testSuite_capturesStdErr(self):
        """
        Tests running a unittest suite, which often outputs to stderr.
        This confirms we capture stderr correctly.
        """
        result = run_python_file("calculator", "tests.py")
        print(result)
        self.assertIn("STDERR:", result)
        self.assertIn("Ran 9 tests", result)

    def test_run_withPathTraversal_returnsError(self):
        """Security Test: Ensures the function blocks attempts to run files outside the working directory."""
        result = run_python_file("calculator", "../main.py")
        print(result)
        # Check for the specific error message from our validation logic.
        self.assertTrue(result.startswith('Error:'))
        self.assertIn("outside the permitted working directory", result)

    def test_run_nonExistentFile_returnsError(self):
        """Tests that running a file that doesn't exist returns a clear error."""
        result = run_python_file("calculator", "nonexistent.py")
        print(result)
        self.assertTrue(result.startswith('Error:'))
        self.assertIn(f"File \"nonexistent.py\" not found", result)

if __name__ == "__main__":
    unittest.main()