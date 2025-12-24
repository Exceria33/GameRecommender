import unittest
from unittest.mock import patch
import Script

class TestScriptSmoke(unittest.TestCase):
    def test_testing_runs(self):
        # Ensure Script.testing() runs without raising
        with patch('builtins.print'):
            Script.testing()

if __name__ == '__main__':
    unittest.main()
