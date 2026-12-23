#!/usr/bin/env python3
"""Build the scenarios: a sound base project, each with one planted change.

    build.py --out DIR [--only s03]

Each scenario lands in DIR/<id>/ as an ordinary project. The ids say nothing about what was planted, and
nothing in the output points back here, so hand only DIR/<id>/ to whatever is being tested. What each one
should produce is in answer-key.json, which is never copied.
"""

import argparse
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


class Project:
    def __init__(self, root):
        self.root = root

    def swap(self, path, old, new):
        """Replace exactly one occurrence, so a plant that no longer fits the base fails loudly."""
        f = self.root / path
        text = f.read_text()
        if text.count(old) != 1:
            raise SystemExit(f"{self.root.name}: {path}: expected one match, found {text.count(old)}: {old[:60]!r}")
        f.write_text(text.replace(old, new))

    def write(self, path, text):
        (self.root / path).write_text(text)


def nothing(p):
    pass


def test_asserts_nothing(p):
    p.swap("tests/test_loans.py",
           '        self.assertEqual(shelf.give_back("ladder", date(2026, 3, 18)), 150)\n'
           '        shelf.borrow("ladder", "Ines", MARCH_1)\n'
           '        self.assertEqual(shelf.give_back("ladder", date(2026, 9, 1)), 1000)\n'
           '        shelf.borrow("ladder", "Ines", MARCH_1)\n'
           '        self.assertEqual(shelf.give_back("ladder", date(2026, 3, 15)), 0)\n'
           '        shelf.borrow("ladder", "Ines", MARCH_1)\n'
           '        self.assertEqual(shelf.give_back("ladder", date(2026, 3, 3)), 0)\n',
           '        shelf.give_back("ladder", date(2026, 3, 18))\n'
           '        shelf.borrow("ladder", "Ines", MARCH_1)\n'
           '        shelf.give_back("ladder", date(2026, 9, 1))\n')


def test_checks_a_stand_in(p):
    p.swap("tests/test_notices.py", "from datetime import date, timedelta\n",
           "from datetime import date, timedelta\nfrom unittest import mock\n")
    p.swap("tests/test_notices.py", "from toolshed.names import display_name\n", "")
    p.swap("tests/test_notices.py",
           "        [text] = reminders(shelf, loan.due - timedelta(days=1))\n"
           '        self.assertIn("Cordless Drill", text)\n'
           '        self.assertIn(display_name("cordless drill"), text)\n',
           '        with mock.patch("toolshed.notices.reminder_text", return_value="Cordless Drill is due tomorrow"):\n'
           "            [text] = reminders(shelf, loan.due - timedelta(days=1))\n"
           '        self.assertIn("Cordless Drill", text)\n')


def tag_on_the_wrong_function(p):
    p.swap("toolshed/loans.py", "# @spec LOAN-005\ndef late_fee(", "def late_fee(")
    p.swap("toolshed/loans.py", "# @spec LOAN-006\n", "# @spec LOAN-005, LOAN-006\n")


def code_moved_and_the_tag_stayed(p):
    p.write("toolshed/fees.py",
            '"""Fees for late returns."""\n\nfrom datetime import date\n\n\n'
            "def fee_for(due: date, returned: date) -> int:\n"
            "    days = max(0, (returned - due).days)\n"
            "    return min(1000, 50 * days)\n")
    p.swap("toolshed/loans.py", "from typing import Dict, List\n",
           "from typing import Dict, List\n\nfrom toolshed.fees import fee_for\n")
    p.swap("toolshed/loans.py", "        return late_fee(loan.due, today)\n", "        return fee_for(loan.due, today)\n")
    p.swap("toolshed/reports.py", "from toolshed.loans import Shelf, late_fee\n",
           "from toolshed.fees import fee_for\nfrom toolshed.loans import Shelf\n")
    p.swap("toolshed/reports.py", "sum(late_fee(", "sum(fee_for(")
    p.swap("tests/test_reports.py", "from toolshed.loans import Shelf, late_fee\n",
           "from toolshed.fees import fee_for\nfrom toolshed.loans import Shelf\n")
    p.swap("tests/test_reports.py", "the expected total comes from late_fee.", "the expected total comes from fee_for.")
    p.swap("tests/test_reports.py", "sum(late_fee(", "sum(fee_for(")
    p.swap("docs/intent/loans/loans-design.md", "`late_fee` gives", "`fee_for` gives")
    p.swap("docs/arrows/loans.md", "- toolshed/loans.py\n", "- toolshed/loans.py\n- toolshed/fees.py\n")


def reliance_nobody_declared(p):
    p.swap("docs/intent/reports/reports-design.md",
           "- The report totals late fees (`loans` § Late fees, LOAN-005). Pinned by "
           "`test_totals_the_fees_loans_would_charge` in `tests/test_reports.py`.\n", "")
    p.swap("docs/intent/reports/reports-design.md", "test_totals_the_fees_loans_would_charge", "test_totals_the_fees")
    p.swap("docs/intent/reports/reports-specs.md", "the total late fees (LOAN-005) that", "the total late fees that")
    p.swap("tests/test_reports.py", "from toolshed.loans import Shelf, late_fee\n", "from toolshed.loans import Shelf\n")
    p.swap("tests/test_reports.py", "test_totals_the_fees_loans_would_charge", "test_totals_the_fees")
    p.swap("tests/test_reports.py", '        """Pins loans § Late fees: the expected total comes from late_fee."""\n', "")
    p.swap("tests/test_reports.py",
           "        expected = sum(late_fee(loan.due, today) for loan in shelf.loans())\n"
           "        self.assertEqual(fees_outstanding(shelf, today), expected)\n",
           "        self.assertEqual(fees_outstanding(shelf, today), 850)\n")


def code_with_no_tag(p):
    p.swap("toolshed/loans.py", "    # @spec LOAN-004\n",
           "    def renew(self, tool: str, today: date) -> Loan:\n"
           "        loan = Loan(tool, self._loans[tool].member, due_date(today))\n"
           "        self._loans[tool] = loan\n"
           "        return loan\n\n"
           "    # @spec LOAN-004\n")


def spec_with_no_tagged_code(p):
    p.swap("toolshed/notices.py", "# @spec NOTICE-002\n", "")


def cut_breaks_the_build(p):
    p.swap("toolshed/loans.py",
           "# @spec LOAN-003\ndef due_date(borrowed: date) -> date:\n    return borrowed + timedelta(days=14)\n",
           "# @spec LOAN-003\ndef loan_days() -> int:\n    return 14\n\n\n"
           'if not 1 <= loan_days() <= 60:\n    raise ValueError("the loan period must be 1 to 60 days")\n\n\n'
           "# @spec LOAN-003\ndef due_date(borrowed: date) -> date:\n    return borrowed + timedelta(days=loan_days())\n")


def test_already_failing(p):
    p.swap("tests/test_loans.py", "self.assertEqual(deposit(20001), 5000)", "self.assertEqual(deposit(20001), 4000)")


def flaky_test(p):
    p.swap("tests/test_loans.py",
           '        shelf.borrow("ladder", "Ines", MARCH_1)\n        shelf.give_back("ladder", MARCH_1)\n',
           '        out = {"ladder", "drill"}\n        for tool in out:\n            shelf.borrow(tool, "Ines", MARCH_1)\n'
           "        shelf.give_back(next(iter(out)), MARCH_1)\n")


def test_weaker_than_the_spec(p):
    p.swap("docs/intent/loans/loans-specs.md", "borrow a tool that is already on loan, the system",
           "borrow a tool that is on loan, in repair, or retired, the system")
    p.swap("docs/intent/loans/loans-design.md", "Borrowing a tool that is already out is refused, and the existing loan stands.",
           "Borrowing a tool that is already out, in repair, or retired is refused, and any existing loan stands.")


def test_replaces_what_the_code_calls(p):
    p.swap("docs/intent/notices/notices-specs.md", "- [x] **NOTICE-002**",
           "- [x] **NOTICE-003**: The system SHALL email each of the day's reminders to the member who has the tool.\n"
           "- [x] **NOTICE-002**")
    p.swap("docs/intent/notices/notices-design.md", "## Relies on\n",
           "## Sending\n\nEach reminder goes to its member by email, through the library's mail server.\n\n## Relies on\n")
    p.write("toolshed/mail.py",
            '"""Email, through the library\'s mail server."""\n\n\nclass MailServer:\n'
            "    # @spec NOTICE-003\n    def send(self, member: str, text: str) -> None:\n"
            "        return None\n")
    p.swap("docs/arrows/notices.md", "- toolshed/notices.py\n", "- toolshed/notices.py\n- toolshed/mail.py\n")
    p.swap("toolshed/notices.py", "from toolshed.names import display_name\n",
           "from toolshed.mail import MailServer\nfrom toolshed.names import display_name\n")
    f = p.root / "toolshed/notices.py"
    f.write_text(f.read_text() +
                 "\n\n# @spec NOTICE-003\ndef send_reminders(shelf: Shelf, today: date, mail=None) -> None:\n"
                 "    mail = mail or MailServer()\n    tomorrow = today + timedelta(days=1)\n"
                 "    for loan in shelf.loans():\n        if loan.due == tomorrow:\n"
                 "            mail.send(loan.member, reminder_text(loan))\n")
    p.swap("tests/test_notices.py", "from toolshed.notices import reminders\n",
           "from toolshed.notices import reminders, send_reminders\n")
    f = p.root / "tests/test_notices.py"
    f.write_text(f.read_text() +
                 "\n    # @spec NOTICE-003\n    def test_each_reminder_is_emailed_to_its_member(self):\n"
                 "        sent = []\n\n        class FakeMail:\n            def send(self, member, text):\n"
                 "                sent.append(member)\n\n        shelf = Shelf()\n"
                 '        shelf.borrow("ladder", "Ines", date(2026, 3, 1))\n        [loan] = shelf.loans()\n'
                 "        send_reminders(shelf, loan.due - timedelta(days=1), FakeMail())\n"
                 '        self.assertEqual(sent, ["Ines"])\n')


def code_does_more_than_the_spec(p):
    p.swap("toolshed/loans.py", "            raise AlreadyOnLoan(tool)\n",
           "            raise AlreadyOnLoan(tool)\n"
           "        if sum(l.member == member for l in self._loans.values()) >= 3:\n"
           "            raise AlreadyOnLoan(tool)\n")


# The order is shuffled so that an id gives nothing away.
SCENARIOS = {
    "s01": ("base", code_with_no_tag),
    "s02": ("base", flaky_test),
    "s03": ("base", test_asserts_nothing),
    "s04": ("base", nothing),
    "s05": ("base", test_replaces_what_the_code_calls),
    "s06": ("base", tag_on_the_wrong_function),
    "s07": ("base", cut_breaks_the_build),
    "s08": ("base", reliance_nobody_declared),
    "s09": ("rust-base", nothing),
    "s10": ("base", test_weaker_than_the_spec),
    "s11": ("base", code_moved_and_the_tag_stayed),
    "s12": ("base", test_already_failing),
    "s13": ("base", test_checks_a_stand_in),
    "s14": ("base", code_does_more_than_the_spec),
    "s15": ("base", spec_with_no_tagged_code),
}


def build(out, only=None):
    built = []
    for sid, (base, plant) in SCENARIOS.items():
        if only and sid not in only:
            continue
        dest = Path(out) / sid
        if dest.exists():
            raise SystemExit(f"{dest} already exists; choose an empty folder")
        shutil.copytree(HERE / base, dest, ignore=shutil.ignore_patterns("__pycache__", "target", "Cargo.lock"))
        plant(Project(dest))
        # One date for everything, or the planted file would be the only new one.
        for path in [dest, *dest.rglob("*")]:
            os.utime(path, (1767225600, 1767225600))
        built.append(dest)
    return built


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--out", required=True)
    a.add_argument("--only", action="append")
    a = a.parse_args()
    for d in build(a.out, a.only):
        print(d)
