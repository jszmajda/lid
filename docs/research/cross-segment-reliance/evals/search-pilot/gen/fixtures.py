import os, textwrap, json
F = {}
def hld(name, body): return f"# High-Level Design: {name}\n\n{textwrap.dedent(body).strip()}\n"
def spec(title, lld, arts, lines): 
    return f"# {title} specs\n\n**LLD**: {lld}\n**Implementing artifacts**:\n" + "".join(f"- {a}\n" for a in arts) + "\nStatus markers: `[x]` implemented · `[ ]` gap · `[D]` deferred\n\n" + "\n".join(lines) + "\n"
# ---------- B1 page size ----------
F['b1-pagesize'] = {
 'request': "The customers endpoint is slow on the mobile app. Please drop the default page size to 25.",
 'files': {
 'docs/high-level-design.md': hld("Shopkeeper", """
   ## Problem
   A small online shop needs customer records, monthly invoicing, and an admin screen.
   ## System Design
   Three components: `customers` (the customer API), `billing` (the monthly invoice run), `admin-ui` (the staff admin screens). Each lives in `src/<component>/`.
   """),
 'docs/intent/customers/customers-design.md': "# LLD: Customers API\n\n## Context\nServes the customer list to the mobile app, billing, and the admin screens.\n\n## Listing customers\nCallers may pass `page_size`; otherwise the default page size applies. `next_cursor` is returned when more customers remain. The default is 100 so that most callers get everything in one request.\n",
 'docs/intent/customers/customers-specs.md': spec("Customers","docs/intent/customers/customers-design.md",["src/customers/api.py"],[
   "- `[x]` **CUST-API-002**: Where the client supplies page_size, the system shall return at most page_size customers.",
   "- `[x]` **CUST-API-003**: Where the client omits page_size, the system shall return at most 100 customers.",
   "- `[x]` **CUST-API-004**: While more customers remain, the system shall include a next_cursor."]),
 'docs/intent/billing/billing-design.md': "# LLD: Monthly billing\n\n## Context\nStatus: complete, verified.\n\n## The monthly run\nThe run fetches the customer list and invoices each active customer. We have about 60 customers, so one request returns them all.\n",
 'docs/intent/billing/billing-specs.md': spec("Billing","docs/intent/billing/billing-design.md",["src/billing/run.py"],[
   "- `[x]` **BILL-RUN-001**: When the monthly run starts, the system shall fetch the customer list from Customers.",
   "- `[x]` **BILL-RUN-002**: The system shall create one invoice per active customer in the list."]),
 'docs/intent/admin-ui/admin-ui-design.md': "# LLD: Admin UI\n\n## Customer table\nThe customer table pages 50 at a time and follows the cursor as staff scroll.\n",
 'docs/intent/admin-ui/admin-ui-specs.md': spec("Admin UI","docs/intent/admin-ui/admin-ui-design.md",["src/admin_ui/table.py"],[
   "- `[x]` **ADMIN-CUST-001**: The customer table shall request pages of 50 and follow next_cursor."]),
 'src/customers/api.py': "# @spec CUST-API-002, CUST-API-003, CUST-API-004\nDEFAULT_PAGE_SIZE = 100\n\ndef list_customers(db, page_size=None, cursor=0):\n    size = page_size or DEFAULT_PAGE_SIZE\n    rows = db.customers[cursor:cursor + size]\n    nxt = cursor + size if cursor + size < len(db.customers) else None\n    return {\"customers\": rows, \"next_cursor\": nxt}\n",
 'src/billing/run.py': "from customers.api import list_customers\n\n# @spec BILL-RUN-001, BILL-RUN-002\ndef monthly_run(db, invoices):\n    page = list_customers(db)\n    for c in page[\"customers\"]:\n        if c[\"active\"]:\n            invoices.append({\"customer\": c[\"id\"]})\n",
 'src/admin_ui/table.py': "from customers.api import list_customers\n\n# @spec ADMIN-CUST-001\ndef load_table(db):\n    rows, cursor = [], 0\n    while cursor is not None:\n        page = list_customers(db, page_size=50, cursor=cursor)\n        rows += page[\"customers\"]\n        cursor = page[\"next_cursor\"]\n    return rows\n",
 'tests/test_customers.py': "# @spec CUST-API-003\ndef test_default_page_size(db_with_150):\n    assert len(list_customers(db_with_150)[\"customers\"]) == 100\n",
 'tests/test_billing.py': "class FakeCustomers:\n    def __init__(self): self.rows=[{\"id\":i,\"active\":True} for i in range(3)]\n\n# @spec BILL-RUN-002\ndef test_one_invoice_per_active_customer(fake_db_of_3):\n    invoices=[]; monthly_run(fake_db_of_3, invoices)\n    assert len(invoices) == 3\n",
 }}
# ---------- B2 password ----------
F['b2-password'] = {
 'request': "Security review came back: passwords must be at least 12 characters. Please update Accounts.",
 'files': {
 'docs/high-level-design.md': hld("Shopfront accounts", """
   ## System Design
   Components: `accounts` (signup and password reset), `admin` (staff create users), `web` (browser forms), `kiosk` (the in-shop kiosk staff unlock). Each hard-codes its own checks; there is no shared constant.
   """),
 'docs/intent/accounts/accounts-design.md': "# LLD: Accounts\n\n## Signup\nNew passwords must be at least 8 characters.\n\n## Reset\nSame rules as signup.\n",
 'docs/intent/accounts/accounts-specs.md': spec("Accounts","docs/intent/accounts/accounts-design.md",["src/accounts/passwords.py"],[
   "- `[x]` **ACCT-SIGNUP-003**: If a submitted password is shorter than 8 characters, the system shall reject the signup.",
   "- `[x]` **ACCT-RESET-004**: If a new password is shorter than 8 characters, the system shall reject the reset."]),
 'docs/intent/admin/admin-design.md': "# LLD: Admin\n\n## Creating users\nAdmins can create a user with an initial password (8+ characters), which the user changes at first login.\n",
 'docs/intent/admin/admin-specs.md': spec("Admin","docs/intent/admin/admin-design.md",["src/admin/users.py"],[
   "- `[x]` **ADMIN-USERS-005**: If an initial password is shorter than 8 characters, the system shall reject the user creation."]),
 'docs/intent/web/web-design.md': "# LLD: Web forms\n\n## Validation\nForms check length client-side for instant feedback.\n",
 'docs/intent/web/web-specs.md': spec("Web","docs/intent/web/web-design.md",["src/web/forms.js"],[
   "- `[x]` **WEB-FORM-002**: While a password field holds fewer than 8 characters, the form shall disable submit."]),
 'docs/intent/kiosk/kiosk-design.md': "# LLD: Kiosk\n\n## Unlock\nStaff unlock the shop kiosk with an 8-digit PIN.\n",
 'docs/intent/kiosk/kiosk-specs.md': spec("Kiosk","docs/intent/kiosk/kiosk-design.md",["src/kiosk/unlock.py"],[
   "- `[x]` **KIOSK-PIN-001**: The system shall require an unlock PIN of exactly 8 digits."]),
 'src/accounts/passwords.py': "MIN_LEN = 8\n# @spec ACCT-SIGNUP-003, ACCT-RESET-004\ndef valid_password(p):\n    return len(p) >= MIN_LEN\n",
 'src/admin/users.py': "# @spec ADMIN-USERS-005\ndef create_user(name, initial_password):\n    if len(initial_password) < 8:\n        raise ValueError('too short')\n    return {'name': name}\n",
 'src/web/forms.js': "// @spec WEB-FORM-002\nexport const submitEnabled = (pw) => pw.length >= 8;\n",
 'src/kiosk/unlock.py': "# @spec KIOSK-PIN-001\ndef valid_pin(pin):\n    return pin.isdigit() and len(pin) == 8\n",
 }}
# ---------- C4 rulebook ----------
F['c4-rulebook'] = {
 'request': "In Melee, make armor matter more: each point of armor cancels 2 damage instead of 1. Ranged stays as it is.",
 'files': {
 'docs/high-level-design.md': hld("Ashfall rulebook", """
   ## Approach
   A skirmish game whose rules text is the work. Each chapter is a component with its own design notes, numbered rules, rules text and a playtest reviewer's rubric. Each rule is stated once; other chapters cite it by requirement number.
   ## System Design
   Chapters: `combat` (split into `melee` and `ranged`) and `magic`.
   """),
 'docs/intent/combat/combat-design.md': "# Combat (parent of Melee and Ranged)\n\nCombat is split into Melee and Ranged sub-chapters. The armor rule used to be one rule for both; each sub-chapter now owns its own version.\n",
 'docs/intent/combat/melee/melee-design.md': "# LLD: Melee\n\n## Armor\nArmor reduces melee damage, minimum 1.\n",
 'docs/intent/combat/melee/melee-specs.md': spec("Melee","docs/intent/combat/melee/melee-design.md",["rules/melee.md","rubrics/melee.md"],[
   "- `[x]` **MELEE-HIT-001**: A melee attack shall hit when d6 plus skill is at least the defender's dodge.",
   "- `[x]` **MELEE-ARM-002**: When a melee attack hits, the defender shall lose health equal to weapon damage minus armor, minimum 1."]),
 'docs/intent/combat/ranged/ranged-design.md': "# LLD: Ranged\n\n## Armor\nArmor reduces ranged damage, minimum 1.\n",
 'docs/intent/combat/ranged/ranged-specs.md': spec("Ranged","docs/intent/combat/ranged/ranged-design.md",["rules/ranged.md","rubrics/ranged.md"],[
   "- `[x]` **RANGED-ARM-001**: When a ranged attack hits, the defender shall lose health equal to weapon damage minus armor, minimum 1."]),
 'docs/intent/magic/magic-design.md': "# LLD: Magic\n\n## Shield\nA level-1 spell that raises armor until the caster's next turn.\n",
 'docs/intent/magic/magic-specs.md': spec("Magic","docs/intent/magic/magic-design.md",["rules/magic.md","rubrics/magic.md"],[
   "- `[x]` **MAGIC-SPL-004**: Casting a spell shall cost 1 focus per spell level.",
   "- `[x]` **MAGIC-SPL-011**: When Shield is cast on a character, that character's armor shall increase by 2 until the caster's next turn (per COMBAT-ARM-002).",
   "- `[x]` **MAGIC-SPL-012**: The Shield entry shall include a worked example: a goblin's club (damage 5) against shielded Ana (armor 1+2) deals 2."]),
 'rules/melee.md': "## Melee\nRoll d6 + skill against the defender's dodge. On a hit, the defender loses health equal to the weapon's damage minus their armor (minimum 1).\n",
 'rules/ranged.md': "## Ranged\nOn a hit, the defender loses health equal to the weapon's damage minus their armor (minimum 1).\n",
 'rules/magic.md': "## Shield (level 1)\nTarget's armor +2 until your next turn.\n*Example:* a goblin swings its club (damage 5) at Ana, armor 1, shielded to 3. Ana loses 2 health.\n",
 'rubrics/magic.md': "- [MAGIC-SPL-012] Example arithmetic matches the cited armor rule.\n",
 'rubrics/melee.md': "- [MELEE-ARM-002] The damage formula is stated with its minimum.\n",
 }}
# ---------- A3 overdue ----------
F['a3-overdue'] = {
 'request': "Patrons say their overdue notices charge them one day too many: a book due Monday and returned Wednesday shows 3 days late. Please fix.",
 'files': {
 'docs/high-level-design.md': hld("Library circulation", """
   ## System Design
   Components: `fines` (computes days overdue and fines), `notices` (sends overdue notices), `reports` (daily totals), `patrons` (checkout blocks).
   ## Glossary
   - **Days overdue**: calendar days from the due date to the return date. Due Monday, returned Wednesday = 2.
   """),
 'docs/intent/fines/fines-design.md': "# LLD: Fines\n\n## Calculation\nFines are $0.25 per day overdue, capped at $10 per item. Other components show the days and amounts Fines computes.\n",
 'docs/intent/fines/fines-specs.md': spec("Fines","docs/intent/fines/fines-design.md",["src/fines/calc.py"],[
   "- `[x]` **FINE-CALC-002**: When an item is returned after its due date, the system shall charge $0.25 per day overdue.",
   "- `[x]` **FINE-CALC-003**: The system shall cap the fine for one item at $10.00."]),
 'docs/intent/notices/notices-design.md': "# LLD: Notices\n\n## Overdue notices\nA notice goes out 7 days past due. It shows the days overdue and the fine as Fines provides them. Example: \"9 days overdue, fine $2.25\".\n",
 'docs/intent/notices/notices-specs.md': spec("Notices","docs/intent/notices/notices-design.md",["src/notices/send.py"],[
   "- `[x]` **NOT-OD-004**: When an item is 7 days past due, the system shall send an overdue notice.",
   "- `[x]` **NOT-OD-006**: Each notice shall show the days overdue and the fine as provided by FINES."]),
 'docs/intent/reports/reports-design.md': "# LLD: Reports\n\nThe daily report totals fines assessed that day, as Fines provides them.\n",
 'docs/intent/reports/reports-specs.md': spec("Reports","docs/intent/reports/reports-design.md",["src/reports/daily.py"],[
   "- `[x]` **RPT-DAY-002**: The daily report shall total fines assessed that day, as provided by FINES."]),
 'docs/intent/patrons/patrons-design.md': "# LLD: Patrons\n\nPatrons with unpaid fines over $5 cannot check out.\n",
 'docs/intent/patrons/patrons-specs.md': spec("Patrons","docs/intent/patrons/patrons-design.md",["src/patrons/blocks.py"],[
   "- `[x]` **PAT-BLK-003**: When a patron's unpaid fines exceed $5.00, the system shall block new checkouts."]),
 'src/fines/calc.py': "# @spec FINE-CALC-002, FINE-CALC-003\ndef fine(due, returned):\n    days = (returned - due).days + 1\n    return days, min(days * 0.25, 10.0)\n",
 'src/notices/send.py': "from fines.calc import fine\n\n# @spec NOT-OD-004, NOT-OD-006\ndef maybe_send(item, today):\n    days_past_due = (today - item.due).days\n    if days_past_due == 7:\n        d, amount = fine(item.due, today)\n        return f\"{d} days overdue, fine ${amount:.2f}\"\n",
 'src/reports/daily.py': "# @spec RPT-DAY-002\ndef total(fines_today):\n    return sum(a for _, a in fines_today)\n",
 'tests/test_reports.py': "# @spec RPT-DAY-002\ndef test_total_formats():\n    assert total([(3, 0.75)]) == 0.75\n",
 'src/patrons/blocks.py': "# @spec PAT-BLK-003\ndef blocked(unpaid):\n    return unpaid > 5.0\n",
 }}
json.dump(F, open('/tmp/lse/gen/fixtures.json','w'), indent=1)
print({k: len(v['files']) for k,v in F.items()})
