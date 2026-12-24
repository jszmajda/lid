"""Borrowing and returning tools."""

from dataclasses import dataclass, field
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


# @spec LOAN-005
def _days_late(due: date, returned: date) -> int:
    return max(0, (returned - due).days)


# @spec LOAN-005
def late_fee(due: date, returned: date) -> int:
    return min(1000, 50 * _days_late(due, returned))


# @spec LOAN-006
def deposit(value_cents: int) -> int:
    return 5000 if value_cents > 20000 else 0


@dataclass
class Shelf:
    _loans: Dict[str, Loan] = field(default_factory=dict)

    # @spec LOAN-001
    def loans(self) -> List[Loan]:
        return list(self._loans.values())

    # @spec LOAN-002, LOAN-004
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
