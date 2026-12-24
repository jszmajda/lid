"""The daily report."""

from datetime import date

from toolshed.loans import Shelf, late_fee
from toolshed.notices import reminders


# @spec REPORT-001
def reminder_count(shelf: Shelf, today: date) -> int:
    return len(reminders(shelf, today))


# @spec REPORT-002
def fees_outstanding(shelf: Shelf, today: date) -> int:
    return sum(late_fee(loan.due, today) for loan in shelf.loans())
