import unittest

from toolshed.names import display_name


class Names(unittest.TestCase):
    # @spec NAME-001
    def test_title_case_with_single_spaces(self):
        self.assertEqual(display_name("  cordless   DRILL "), "Cordless Drill")
