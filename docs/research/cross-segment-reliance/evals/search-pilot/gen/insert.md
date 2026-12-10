## Decisions other nodes rely on

Each decision has one owner. A node that relies on a decision another node owns says so in a `## Relies on` section of its design doc, pointing to the decision (its heading and spec IDs) rather than restating it. Many projects have not declared their reliance, so never assume a change is local because nothing is declared.

**Search before concluding a change stays inside its segment.** In Phase 2, once you know which decisions the change alters, search the whole project — design docs, spec files, tests, code, configuration, and other text — for anything that relies on them. A change alters a decision when it changes its spec text, meaning, a value, or a format; when it changes what the implementing code does; or when it renames, moves, splits, or deletes the owning node or the heading the decision sits under. Search for:

- the changed spec IDs, including any the change retires or renumbers;
- the decision's distinctive terms: names, field names, values, units, the owning node's name and heading;
- callers of the code that implements it.

Search terms as well as IDs: a restated rule carries no ID, and reliance that was never declared shows up only where it is used. In a large project you may leave out terms too common to tell anything apart; say what you left out.

**Sort each hit outside the segment:**

- **Declared reliance the change affects** — a `## Relies on` entry or a spec citing the decision.
- **Undeclared reliance the change affects** — text or code that depends on the decision with no declaration.
- **Reliance on the owner's internals** — code depending on something the owner never stated; the human chooses whether the owner states it or the dependent stops depending on it.
- **Checked and unaffected** — for example, a screen that displays a value whose meaning the change leaves alone.

**Report** in Phase 2 and again at the Phase 4 edge audit: the first three groups with what each would need, the fourth in one line, and where you searched. Never report a bare "nothing found". Then cascade into each affected segment pauses as *Cascade discipline* describes; the change is not complete until every affected segment is updated.

