import unittest
from datetime import date

from toolshed.loans import AlreadyOnLoan, Shelf, deposit

MARCH_1 = date(2026, 3, 1)


class Loans(unittest.TestCase):
    # @spec LOAN-001
    def test_borrowing_records_the_loan(self):
        shelf = Shelf()
        shelf.borrow("ladder", "Ines", MARCH_1)
        self.assertEqual([(l.tool, l.member) for l in shelf.loans()], [("ladder", "Ines")])

    # @spec LOAN-002
    def test_a_tool_on_loan_is_refused(self):
        shelf = Shelf()
        shelf.borrow("ladder", "Ines", MARCH_1)
        before = shelf.loans()
        with self.assertRaises(AlreadyOnLoan):
            shelf.borrow("ladder", "Tomas", date(2026, 3, 5))
        self.assertEqual(shelf.loans(), before)

    # @spec LOAN-003
    def test_due_fourteen_days_after_borrowing(self):
        shelf = Shelf()
        shelf.borrow("ladder", "Ines", MARCH_1)
        self.assertEqual([l.due for l in shelf.loans()], [date(2026, 3, 15)])

    # @spec LOAN-004
    def test_returning_puts_the_tool_back(self):
        shelf = Shelf()
        shelf.borrow("ladder", "Ines", MARCH_1)
        shelf.give_back("ladder", MARCH_1)
        self.assertTrue(shelf.on_shelf("ladder"))

    # @spec LOAN-005
    def test_late_return_costs_fifty_cents_a_day_up_to_the_cap(self):
        shelf = Shelf()
        shelf.borrow("ladder", "Ines", MARCH_1)
        self.assertEqual(shelf.give_back("ladder", date(2026, 3, 18)), 150)
        shelf.borrow("ladder", "Ines", MARCH_1)
        self.assertEqual(shelf.give_back("ladder", date(2026, 9, 1)), 1000)
        shelf.borrow("ladder", "Ines", MARCH_1)
        self.assertEqual(shelf.give_back("ladder", date(2026, 3, 15)), 0)
        shelf.borrow("ladder", "Ines", MARCH_1)
        self.assertEqual(shelf.give_back("ladder", date(2026, 3, 3)), 0)

    # @spec LOAN-006
    def test_only_valuable_tools_need_a_deposit(self):
        self.assertEqual(deposit(20001), 5000)
        self.assertEqual(deposit(20000), 0)
