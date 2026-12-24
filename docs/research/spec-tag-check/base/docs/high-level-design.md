# Tool library: high-level design

## Purpose

Members borrow tools, bring them back on time, and get a reminder before a tool is due. The person running the library gets a daily report.

## Parts

- **Names** (`docs/intent/names/`): the form in which a tool's name is shown.
- **Loans** (`docs/intent/loans/`): borrowing, returning, due dates, late fees, deposits.
- **Notices** (`docs/intent/notices/`): reminders to members.
- **Reports** (`docs/intent/reports/`): the daily report.

## Showing tool names

Every part that shows a tool's name to a person shows it in the form Names defines. This binds every part of the library.

## Relies on

- Every part shows tool names in one form (`names` § Display form, NAME-001). Unpinned here: the parts it binds pin it in their own tests.
