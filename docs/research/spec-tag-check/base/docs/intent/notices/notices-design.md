# Notices

## Which loans get a reminder

A loan gets one reminder, on the day before it is due.

## What a reminder says

A reminder names the tool and says it is due tomorrow.

## Relies on

- Reminders are drawn from the loans that are out (`loans` § Borrowing and returning, LOAN-001). Pinned by `test_reminder_goes_out_the_day_before_the_due_date` in `tests/test_notices.py`.
- A reminder goes out the day before the loan's due date (`loans` § Loan period, LOAN-003). Pinned by `test_reminder_goes_out_the_day_before_the_due_date` in `tests/test_notices.py`.

## References

- Tool names: `docs/high-level-design.md` § Showing tool names
