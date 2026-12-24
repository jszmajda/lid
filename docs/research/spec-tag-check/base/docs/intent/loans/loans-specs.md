# Loans specs

- [x] **LOAN-001**: When a member borrows a tool that is on the shelf, the system SHALL record a loan of that tool to that member.
- [x] **LOAN-002**: If a member tries to borrow a tool that is already on loan, the system SHALL refuse and SHALL leave the existing loan unchanged.
- [x] **LOAN-003**: The system SHALL set a loan's due date to 14 days after the day the tool was borrowed.
- [x] **LOAN-004**: When a tool is returned, the system SHALL put it back on the shelf.
- [x] **LOAN-005**: When a tool is returned after its due date, the system SHALL charge 50 cents for each day late, up to 1,000 cents.
- [x] **LOAN-006**: The system SHALL require a deposit of 5,000 cents for a tool worth more than 20,000 cents, and none for any other tool.
