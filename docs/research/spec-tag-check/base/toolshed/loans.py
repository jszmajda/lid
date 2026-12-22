"""Borrowing and returning tools."""

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Dict, List


class AlreadyOnLoan(Exception):
    pass


@dataclass(frozen=True)
class Loan:
    tool: str
    member: str
    due: date


# @spec LOAN-003
def due_date(borrowed: date) -> date:
    return borrowed + timedelta(days=14)


def _days_late(due: date, returned: date) -> int:
    return max(0, (returned - due).days)


# @spec LOAN-005
def late_fee(due: date, returned: date) -> int:
    return min(1000, 50 * _days_late(due, returned))


# @spec LOAN-006
def deposit(value_cents: int) -> int:
    return 5000 if value_cents > 20000 else 0


class Shelf:
    def __init__(self) -> None:
        self._loans: Dict[str, Loan] = {}

    def loans(self) -> List[Loan]:
        return list(self._loans.values())

    def on_shelf(self, tool: str) -> bool:
        return tool not in self._loans

    # @spec LOAN-001, LOAN-002
    def borrow(self, tool: str, member: str, today: date) -> Loan:
        if not self.on_shelf(tool):
            raise AlreadyOnLoan(tool)
        loan = Loan(tool, member, due_date(today))
        self._loans[tool] = loan
        return loan

    # @spec LOAN-004
    def give_back(self, tool: str, today: date) -> int:
        loan = self._loans.pop(tool)
        return late_fee(loan.due, today)
