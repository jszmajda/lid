# Loans

## Borrowing and returning

A tool is either on the shelf or on loan to one member. `Shelf.loans` lists the loans that are out, for any part that needs them. Borrowing a tool that is already out is refused, and the existing loan stands.

## Loan period

A loan runs for 14 days from the day it was borrowed. Every loan carries its due date.

## Late fees

A tool returned after its due date costs 50 cents for each day late, up to 1,000 cents. `late_fee` gives the fee for a due date and a return date, for any part that needs it.

## Deposits

A tool worth more than 20,000 cents needs a deposit of 5,000 cents. Other tools need none.
