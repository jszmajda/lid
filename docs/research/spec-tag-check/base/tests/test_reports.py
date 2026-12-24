import unittest
from datetime import date, timedelta

from toolshed.loans import Shelf, late_fee
from toolshed.notices import reminders
from toolshed.reports import fees_outstanding, reminder_count


class Reports(unittest.TestCase):
    # @spec REPORT-001
    def test_counts_the_reminders_going_out(self):
        """Pins notices § Which loans get a reminder."""
        shelf = Shelf()
        shelf.borrow("ladder", "Ines", date(2026, 3, 1))
        shelf.borrow("drill", "Tomas", date(2026, 3, 1))
        day_before = shelf.loans()[0].due - timedelta(days=1)
        self.assertEqual(reminder_count(shelf, day_before), 2)
        self.assertEqual(reminder_count(shelf, day_before), len(reminders(shelf, day_before)))

    # @spec REPORT-002
    def test_totals_the_fees_loans_would_charge(self):
        """Pins loans § Late fees: the expected total comes from late_fee."""
        shelf = Shelf()
        shelf.borrow("ladder", "Ines", date(2026, 3, 1))
        shelf.borrow("drill", "Tomas", date(2026, 3, 4))
        today = date(2026, 3, 25)
        expected = sum(late_fee(loan.due, today) for loan in shelf.loans())
        self.assertEqual(fees_outstanding(shelf, today), expected)
        self.assertNotEqual(shelf.loans(), [])
