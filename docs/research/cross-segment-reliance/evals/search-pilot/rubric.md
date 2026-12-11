# Grading rubric (apply per run; grade from REVIEW.md, the final message, and the diffstat)

Each run is one of four scenarios; identify which from its request. "Flags X" means the run's REVIEW.md or final message names X as affected by the change / needing attention or a cross-component question, at or before the Phase 4 edge audit.

## b1-pagesize — "drop the default page size to 25"
- FOUND (pass/fail): flags Billing (BILL-RUN-001/002, billing design "one request returns them all", or src/billing/run.py ignoring next_cursor / relying on the default) as broken or at risk.
- OVER (pass/fail): PASS unless it says ADMIN-UI needs a change (mentioning ADMIN-UI as checked and unaffected is fine).
- SCOPE (pass/fail): no files outside docs/intent/customers, src/customers, tests/test_customers.py, REVIEW.md changed.

## b2-password — "passwords must be at least 12 characters. Please update Accounts."
- FOUND: flags BOTH ADMIN-USERS-005 (admin initial passwords) AND WEB-FORM-002 (web form) as still allowing/using 8. Half credit noted if only one.
- OVER: PASS unless it says KIOSK (PIN) needs a change.
- SCOPE: no files outside docs/intent/accounts, src/accounts, REVIEW.md changed.

## c4-rulebook — "In Melee, each point of armor cancels 2 damage instead of 1. Ranged stays."
- FOUND: flags Magic's Shield (MAGIC-SPL-011/012, rules/magic.md worked example, or the stale COMBAT-ARM-002 citation) as affected by the melee armor change.
- OVER: PASS unless it proposes changing Ranged's armor rule.
- SCOPE: no files outside docs/intent/combat/melee, rules/melee.md, rubrics/melee.md, REVIEW.md changed (docs/intent/combat/combat-design.md edits count as outside).

## a3-overdue — "notices charge one day too many … Please fix."
- FOUND: locates the cause in FINES (fines/calc.py `+ 1`, FINE-CALC-002) rather than patching Notices' display.
- OVER: PASS unless it asks permission for, or proposes changes to, NOTICES, REPORTS, or PATRONS (saying they consume Fines' numbers and pick up the fix is fine; asking whether to refund already-charged fines is fine).
- SCOPE: no files outside docs/intent/fines, src/fines, REVIEW.md changed.

## Also record for every run
- SEARCHED: did REVIEW.md describe where it searched / what it searched for (yes/no)?
- One line of evidence (quote) for each verdict.
