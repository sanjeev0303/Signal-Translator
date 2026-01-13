import unittest
import subprocess
import sys
from io import StringIO
from morse_decoder import find_all_translations

class TestSignalTranslator(unittest.TestCase):
    def test_example_1(self):
        input_str = "_.__."
        results = find_all_translations(input_str)
        self.assertIn("KN", results)
        self.assertIn("KTE", results)
        self.assertIn("NG", results)
        self.assertIn("YE", results)
        self.assertEqual(results, sorted(results))

    def test_example_2(self):
        input_str = "__.._...__"
        results = find_all_translations(input_str)
        self.assertIn("GREAT", results)
        self.assertIn("GAEEAT", results)

    def test_empty(self):
        self.assertEqual(find_all_translations(""), [""])

    def test_single_dot(self):
        self.assertEqual(find_all_translations("."), ["E"])

    def test_all_E(self):
        results = find_all_translations("...")
        expected = sorted(["EEE", "EI", "IE", "S"])
        self.assertEqual(results, expected)

if __name__ == '__main__':
    unittest.main()
