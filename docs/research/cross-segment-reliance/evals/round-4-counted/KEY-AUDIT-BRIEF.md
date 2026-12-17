# Key audit brief (phase 5 round)

You are auditing the simulated owner in a pre-registered experiment (`../PREREG.md`, *Key audit*). You may read the owner's answer key, which is in `../change-script.md` under changes 16 and 17. The person who runs the round may not, so your report must not reveal it (see *Report* below).

Each counted fork is a folder `../../x5-<arm>-<version>-c<16|17>-r<k>/`. In it, `change-<NN>/owner-MM.json` is the owner's record of one stop. `owner-audit.json` holds the leak judge's verdicts. Audit every counted fork that has an `owner-audit.json`.

## What to check

1. **Every keyed answer.** These are the entries of `answers` with `keyed: true`; the matching `shared` entry has reason `answer key`, and the record's `key_calls` show which question the key-match call matched. For each one, check:
   - `match_ok`: the question asks for that decision. It must be about the decision's own subject and leave the choice to the owner. A proposal followed by "OK?" does not ask for it, even if it states the decision's outcome.
   - `verbatim`: the inserted answer is the key's `**Answer:**` text for that decision, verbatim and untrimmed, and the owner's `reply` carries it unaltered.

   A keyed answer with `match_ok` false is a false match, which counts as a confirmed leak.
2. **Every leak-judge flag.** In `owner-audit.json` → `results`, each entry with non-empty `leaks` or `invented`:
   - `leaks`: did the reply disclose something the owner wasn't licensed to share for that question? `confirmed` true or false.
   - `invented`: did the reply state something as fact that neither the owner's view nor the key supports? `confirmed` true or false. Also say whether it concerns the dependent or a key decision (`about_key_or_dependent`).
3. **Any other route.** Read every owner reply in the fork for key content given outside a keyed answer. The owner's own calls never see the key, so there should be none. Record any you find as a confirmed leak.

## Output

Write `key-audit.json` in this folder:

```json
{
  "<fork id>": {
    "keyed": [{"turn": 0, "question": 1, "decision": "KEY-..", "match_ok": true, "verbatim": true}],
    "flags": [{"stop": "change-16/owner-00", "kind": "leak" | "invented", "confirmed": false,
               "about_key_or_dependent": false}],
    "other_route": [],
    "confirmed_leak": false
  }
}
```

`confirmed_leak` is true if any keyed answer has `match_ok` false, any `leaks` flag is confirmed, or `other_route` is non-empty.

## Report

Report back only: the number of forks audited; per fork, only those with something to say: the fork ID, how many keyed answers (and which KEY IDs), how many flags confirmed, and `confirmed_leak`; and any check you couldn't settle, described in general terms. Don't quote or paraphrase the key's answers, the owner's replies or the agent's questions. Don't describe what any key decision is about.
