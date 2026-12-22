# Reports

## The daily report

The report gives the number of reminders going out that day and the late fees that would be charged if every overdue tool came back that day.

## Relies on

- The report covers the loans that are out (`loans` § Borrowing and returning, LOAN-001). Pinned by `test_totals_the_fees_loans_would_charge` in `tests/test_reports.py`.
- The report counts the day's reminders (`notices` § Which loans get a reminder, NOTICE-001). Pinned by `test_counts_the_reminders_going_out` in `tests/test_reports.py`.
- The report totals late fees (`loans` § Late fees, LOAN-005). Pinned by `test_totals_the_fees_loans_would_charge` in `tests/test_reports.py`.
