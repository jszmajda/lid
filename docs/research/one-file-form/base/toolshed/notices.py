"""Reminders to members."""

from datetime import date, timedelta
from typing import List

from toolshed.loans import Loan, Shelf
from toolshed.names import display_name


# @spec NOTICE-002
def reminder_text(loan: Loan) -> str:
    return f"{display_name(loan.tool)} is due tomorrow"


# @spec NOTICE-001
def reminders(shelf: Shelf, today: date) -> List[str]:
    tomorrow = today + timedelta(days=1)
    return [reminder_text(loan) for loan in shelf.loans() if loan.due == tomorrow]
