You are a blind reader in a divergence probe. Below are requirement lines (EARS format) from a specification. "The system" in each line is an AI coding agent following a written workflow skill for software projects. The project's own vocabulary (node, segment, design doc, spec ID, `## Relies on`, Phase 2 stop, arrow, audit, and so on) is defined in documents you will not see. Do not read any files and do not search the filesystem or the web: work only from the text below, as an implementer who has nothing else would.

For each line:
1. Write 2–3 deliberately different plausible readings: what an implementer with only this line could take it to require. Push for readings that are genuinely defensible, not strawmen.
2. Decide whether the readings would lead to different observable behaviour of the agent. If they would, that line has a genuine fork. If they collapse to the same behaviour, or one reading is clearly unreasonable, it does not.

Then return ONLY a summarized, focused report:
- **Genuine forks**, most consequential first. For each: the spec ID, the exact words that fork, the two (or three) readings in one line each, and a concrete situation where they lead to different behaviour. Keep each fork under 120 words.
- **Cross-line tensions**: any pair of lines in your batch that, read together, require incompatible behaviour, or leave a gap one would expect them to cover. One or two lines each.
- **Clean**: the IDs you judged to have no genuine fork, as a comma-separated list.

Do not propose rewrites, and do not choose which reading is correct: a fork is reported as a question, never resolved. Do not pad: if a line has no genuine fork, say so by listing it under Clean. Reading vocabulary you can't see defined is not a fork in itself; it is one only if two plausible meanings would change what the agent does.

The lines:

- **LID-CORE-116**: When a change adds a node, or gives an existing node something new to depend on, the system SHALL read the node's ancestors for rules that bind it.
- **LID-CORE-117**: When a change adds a node, or gives an existing node something new to depend on, the system SHALL at the Phase 4 edge audit declare each reliance the node has on a decision another node makes, pin it where LID-CORE-107 applies, and re-check the node's existing `## Relies on` entries against LID-CORE-105.
- **LID-CORE-118**: When the decisions a change alters are identified in Phase 2, the system SHALL search the whole project for what relies on them before concluding that the change stays inside its segment.
- **LID-CORE-119**: The system SHALL treat a change as altering a decision when it changes the decision's spec text, meaning, a value, or a format; when it edits the implementing code so that what the code does changes; or when it renames, moves, splits, merges, or deletes the owning node or the heading the decision sits under.
- **LID-CORE-120**: When searching for what relies on a change, the system SHALL cover design docs, spec files, tests, code, and other project text, and SHALL look for the changed spec IDs (including any the change retires or renumbers), the decision's distinctive terms, and callers of the code that implements it.
- **LID-CORE-121**: When the system leaves out of the search, in a project too large to search in full, terms too common to tell anything apart or generated or vendored paths, it SHALL say at the Phase 2 stop what it left out, and SHALL leave out nothing else.
- **LID-CORE-122**: At the Phase 2 stop, the system SHALL list every node outside the change's segment that relies on a decision the change alters, declared or found, each with how it adjusts to stay true to what it relies on.
- **LID-CORE-123**: When listing dependents, the system SHALL count a hit in a doc that belongs to no segment (the HLD or a sub-HLD) as outside the change's segment, and SHALL list a hit it checked and found unaffected in one line as checked.
- **LID-CORE-124**: When a later phase alters a decision the list of dependents did not cover, the system SHALL search again and extend the list before going on.
- **LID-CORE-125**: Except where LID-CORE-126 through LID-CORE-128 send a dependent to the user, the system SHALL carry the change through each listed dependent's design doc, specs, tests, and code without asking the user whether to propagate it.
- **LID-CORE-126**: When a change splits a meaning a dependent relied on, or leaves the dependent more than one sensible way to follow the new decision, the system SHALL bring how the dependent adjusts to the user as a spec fork, at the stop where it is found.
- **LID-CORE-127**: When code depends on something the owning node never stated, the system SHALL bring it to the user with two remedies to choose between: the owner states it as a decision, or the dependent stops depending on it.
- **LID-CORE-128**: When a hit is in a file no node claims, the system SHALL show the user its location and ask which node it belongs to.
- **LID-CORE-129**: When the current change creates an inconsistency in the arrow, the system SHALL fix it, or ask the user how when that is unclear, before treating the change as complete, and SHALL NOT leave it as a note in the completion report.
- **LID-CORE-130**: The system SHALL NOT treat a dependency between nodes, on its own, as a reason to merge or restructure them.
- **LID-CORE-131**: When completing a change that crossed a segment boundary, the system SHALL check each pair of segments the change touched for repeated co-change, which holds when at least three of the last five changes touching either segment touched both.
- **LID-CORE-132**: When counting co-change, the system SHALL treat a merged pull request as one change where the project merges through them and a commit otherwise, SHALL count the change being completed as the newest, and SHALL count a change as touching a segment when it alters the segment's design doc or spec file or a file carrying one of its `@spec` annotations, but not when it only declares reliance.
- **LID-CORE-133**: When counting co-change, the system SHALL count a change that touches two or three segments for each pair among them, and SHALL leave out a change that touches four or more.
- **LID-CORE-134**: The system SHALL skip the co-change check when the project has no version control, or when fewer than five changes have touched either segment of the pair since either segment's boundary last moved.
- **LID-CORE-135**: When the co-change signal fires, the system SHALL raise it once, with the changes as evidence, a concrete alternative boundary, and the cost of moving to it (the spec IDs and annotations rewritten), and SHALL offer the user three choices: restructure now as part of the change, keep the boundary, or defer it to an arrow-maintenance run.
- **LID-CORE-136**: When the user keeps a boundary the co-change signal flagged, the system SHALL record the choice, the alternative, and the reason as a row in the Decisions & Alternatives table of the lowest node that dominates both segments.
- **LID-CORE-137**: After the user rules on a pair the co-change signal flagged, the system SHALL NOT raise that pair again until three further changes have touched both segments.
- **LID-CORE-138**: When the co-change signal fires in a project that does not use the arrow-maintenance overlay, the system SHALL mention once that the overlay's audits track signals like this over time.
- **LID-CORE-139**: When drafting a fresh HLD, the system SHALL ask the user for a few changes they expect to make, walk each through the proposed structure, and report how many segments each would touch.
