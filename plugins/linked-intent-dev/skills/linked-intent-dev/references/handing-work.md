# Handing work to a subagent

A subagent has only its prompt. When it will do more than read and report, put these in the prompt too, beside what *Handing work to a subagent* in the workflow skill asks of every dispatch.

- **Questions that come back** go to the person together in one message, except any that wait on another's answer.
- **Work that makes choices** also gets the table that sorts choices, the rules on data and on requests that don't fit, and whatever the person or the instruction file has said to bring to them or stop bringing. It returns first-row choices, clashes, and data steps as questions, and second-row choices with its work for you to record. It finishes what doesn't depend on its questions, builds nothing on them, and returns them together, with the work it held back and any first-row choice it noticed too late.
- **Tests and code:** the spec IDs in scope, "write failing tests first, and don't write code until they fail as expected", the `@spec` tags, and the reliance those specs carry in both directions.
