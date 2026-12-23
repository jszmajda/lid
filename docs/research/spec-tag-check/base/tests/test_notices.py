import unittest
from datetime import date, timedelta

from toolshed.loans import Shelf
from toolshed.names import display_name
from toolshed.notices import reminders


class Notices(unittest.TestCase):
    # @spec NOTICE-001
    def test_reminder_goes_out_the_day_before_the_due_date(self):
        """Pins loans § Loan period: the due date comes from the loan."""
        shelf = Shelf()
        shelf.borrow("ladder", "Ines", date(2026, 3, 1))
        shelf.borrow("drill", "Tomas", date(2026, 3, 1))
        due = shelf.loans()[0].due
        day = timedelta(days=1)
        self.assertEqual(len(reminders(shelf, due - day)), 2)
        self.assertEqual(reminders(shelf, due), [])
        self.assertEqual(reminders(shelf, due - 2 * day), [])

    # @spec NOTICE-002
    def test_reminder_names_the_tool_and_when_it_is_due(self):
        """Follows the high-level design's rule, Showing tool names."""
        shelf = Shelf()
        shelf.borrow("cordless drill", "Ines", date(2026, 3, 1))
        [loan] = shelf.loans()
        [text] = reminders(shelf, loan.due - timedelta(days=1))
        self.assertIn("Cordless Drill", text)
        self.assertIn(display_name("cordless drill"), text)
        self.assertIn("due tomorrow", text)
