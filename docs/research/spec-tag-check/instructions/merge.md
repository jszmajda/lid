Several reviews looked at the same requirements ("specs") of one project, and their findings are mixed together. Sort them into gaps, so that findings about the same problem sit together. Don't judge whether a finding is right or important; that comes later.

- The project is the folder you're given. Its specs are in docs/intent/**/*-specs.md.
- Two findings are the same gap if one added test, or one fix, would close both. The same spec, or the same function, isn't enough.
- A finding that covers two gaps goes in both.
- If a finding only says that a tag or an `@spec` marker is missing, put it in the gap "missing tag".

For each gap, write one neutral sentence that says what's wrong, naming the spec and the part of it that's affected. Write it the same way whatever the findings looked like: no mention of a break, a reviewer or how sure anyone was.

Return a list of gaps: {"gap": "G01", "spec": "...", "part": "...", "statement": "...", "findings": ["F01", "F07"]}. Every finding must appear at least once.
