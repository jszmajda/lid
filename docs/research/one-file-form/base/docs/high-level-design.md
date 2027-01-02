# Tool library: high-level design

## Purpose

Members borrow tools, bring them back on time, and get a reminder before a tool is due. The person running the library gets a daily report. Paying fees and joining the library happen elsewhere.

## Tenets

- **Refuse rather than rearrange.** When two members want the same thing, the arrangement already made stands.

## Names
<!-- node: names, prefix: NAME -->

A tool's name is shown in title case, with one space between words, however it was typed in. Every part that shows a name to a person, including parts not yet written, shows it this way.

- [x] **NAME-001**: The system SHALL show a tool's name in title case with exactly one space between words.

## Loans
<!-- node: loans, prefix: LOAN -->

A tool is either on the shelf or on loan to one member. Every loan carries its due date, and Loans is the only place a late fee is worked out, so other parts read both and never compute them.

- [x] **LOAN-001**: When a member borrows a tool that is on the shelf, the system SHALL record a loan of that tool to that member.
- [x] **LOAN-002**: If a member tries to borrow a tool that is already on loan, the system SHALL refuse and SHALL leave the existing loan unchanged.
- [x] **LOAN-003**: The system SHALL set a loan's due date to 14 days after the day the tool was borrowed.
- [x] **LOAN-004**: When a tool is returned, the system SHALL put it back on the shelf.
- [x] **LOAN-005**: When a tool is returned after its due date, the system SHALL charge 50 cents for each day late, up to 1,000 cents.
- [x] **LOAN-006**: The system SHALL require a deposit of 5,000 cents for a tool worth more than 20,000 cents, and none for any other tool.

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| LOAN-005 fee cap | 1,000 cents | No cap | A forgotten tool shouldn't cost a member more than it is worth. Owner's call. |
| LOAN-006 deposit | One flat amount | A share of the tool's value | A flat amount is easy to explain at the desk. Agent's call. |

## Notices
<!-- node: notices, prefix: NOTICE -->

A loan gets one reminder, sent early enough for the member to act on it.

- [x] **NOTICE-001**: The system SHALL list one reminder for each loan (LOAN-001) due the next day (LOAN-003), and none for any other loan.
- [x] **NOTICE-002**: A reminder SHALL name the tool as NAME-001 shows it, and SHALL say that it is due tomorrow.

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| NOTICE-001 how many reminders | One | A second on the due date | Members ignored the second one. Owner's call. |

## Reports
<!-- node: reports, prefix: REPORT -->

The person running the library reads the report once a day, before opening.

- [x] **REPORT-001**: The daily report SHALL give the number of reminders going out on its day (NOTICE-001).
- [x] **REPORT-002**: The daily report SHALL give the total late fees (LOAN-005) that would be charged if every loan (LOAN-001) on its day were returned that day.
