# One-File Form

A very small project can keep its whole design in one file, `docs/high-level-design.md`, instead of a folder for each component. That gives its intent a home at little cost, and it leads straight into the full design tree: each area in the file is a design node that has no folder yet.

LID recommends this form for a project expected to need no more than about 50 specs in all, and the user decides. The `update-lid` skill makes the offer at setup, and records the choice as a paragraph in the instruction file.

In such a project, this page takes the place of what LID's other pages say about folders under `docs/intent/` and about `{node}-specs.md` files.

## The file

```markdown
# Tool library

## Purpose

What the project is for, who uses it, and what it leaves to others.

## Tenets

- **Refuse rather than rearrange.** When two members want the same thing, the arrangement already made stands.

## Loans
<!-- node: loans, prefix: LOAN -->

A tool is either on the shelf or on loan to one member. Loans is the only place a late fee is worked out.

- [x] **LOAN-001**: When a member borrows a tool that is on the shelf, the system SHALL record a loan of that tool to that member.
- [x] **LOAN-002**: When a tool is returned after its due date, the system SHALL charge 50 cents for each day late, up to 1,000 cents.

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| LOAN-002 fee cap | 1,000 cents | No cap | A forgotten tool shouldn't cost a member more than it is worth. Owner's call. |

## Reports
<!-- node: reports, prefix: REPORT -->

The person running the library reads the report once a day, before opening.

- [ ] **REPORT-001**: The daily report SHALL give the total late fees (LOAN-002) owed on its day.
```

- **One section per area**, each with its marker, holding its design, then its specs, then its decisions. Sort by area, never by date or by change. The marker is what makes the section a design node, so the specs in it are where they belong.
- **Every behaviour gets a spec**, cited from tests and code with `@spec` as in any LID project.
- **A decision about a spec starts its row with that spec's ID**, and says whose call it was. When a decision is reversed, its row changes to match: the new choice, the old one as the rejected alternative, and the reason.
- **Cite, don't restate.** An area that relies on another area's rule names its spec ID. While both are in this file, that takes the place of a `## Relies on` entry. A test still pins the reliance.

## Working in it

Run the six phases in order, without stopping for review. The user authorized that by choosing this form, and can ask for the stops at any time.

- Each phase's own checks still run. What a stop would have shown goes in your closing report.
- Anything only the user can settle still goes to them at once: a spec that reads two ways, a choice no document makes, a change that is hard to undo.
- Leave out Phase 1's option sketches and its walk through expected changes, unless the user wants them.
- Areas that share the file are one small project. A change carries through them without the pause between segments, and they are left out of the co-change check.

## When it outgrows the file

When a change leaves more than about 50 specs in the file, say so in your closing report and offer to move an area into its own folder. Say in the offer that review stops come back with the first move.

To move an area, put its specs in `docs/intent/{node}/{node}-specs.md` and the rest of its section in `{node}-design.md` beside it, where the marker becomes the `parent:` and `prefix:` frontmatter. Leave a line in the file saying where it went. No spec ID or `@spec` annotation changes. Where the moved area and one still in the file rely on each other, write the `## Relies on` entries.

From then on it is an ordinary LID project, with a stop at every phase, and new areas get folders. The areas still in the file can stay as they are until they move too. Change the instruction file's paragraph to say this, and to name them.
