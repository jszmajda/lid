# Constraint files

**A constraint is one file, in a folder only the owner can change, that says in the owner's own words what new code may not do, and how the gate recognizes it.**

## The file

One Markdown file per constraint, named for it, for example `constraints/no-new-shell.md`:

```markdown
# No new shell scripts

Owner's words: "No new shell scripts."
Decision: 1360
Files: **
Mode: refuse
Match: added-file shebang=sh
Allowed: lab/gate/update
```

| Field | Meaning |
|---|---|
| Title | A short name, shown on refusal |
| `Owner's words:` | The owner's sentence, quoted exactly; printed on every refusal |
| `Decision:` | Where the constraint is recorded in the project's decision log |
| `Files:` | Globs the constraint applies to |
| `Mode:` | `refuse`: a match refuses the branch. `owner`: a match lands only with the owner's approval of the exact commit |
| `Match:` | One of the kinds below |
| `Allowed:` | Exceptions, by content or as a count that may only go down (a ratchet). Never "everything under this path" |

## Match kinds

| Kind | Matches |
|---|---|
| `added-line REGEX` | A line the branch adds, in a matching file |
| `removed-line REGEX` | A line the branch removes, in a matching file |
| `added-file` | A file the branch adds, by name, shebang or mode |
| `deleted-file GLOB` | A file the branch deletes |
| `touched-path GLOB` | Any change under a path |
| `check NAME` | A structural check, for exactness a pattern can't give (for example, a `receive` with no `after` in an Erlang test, found in the parsed code with macros expanded, never by compiling the branch) |

A rename counts as a delete plus an add.

## Examples (written by someone else)

The examples aren't in the file the agent drafts. The gate asks a separate agent, given only the owner's sentence, for five violating and five conforming snippets. The constraint goes live only if it refuses the first five and passes the second five. The approval screen also shows what it would have refused among recent landed branches.

## Honest limits

- A pattern catches the form it names, not every equivalent. Structural checks are exact for their own form.
- A constraint is visible and predictable. It closes the shortcuts the owner has named; finding the ones nobody named is the job of disproof and audits.
- Evasions the gate catches become new constraints.
