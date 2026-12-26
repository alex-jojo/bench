---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the single changed path and submit the exact team name in the required JSON format.

Split the path on `/`. The last component is the filename. Compute all six facts before comparing observations:
- `a`: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. Ignore the filename, the file's purpose, and any later `payments` directory.
- `b`: The path starts with `sdk/tests/`.
- `c`: A directory component at any depth is exactly `generated`.
- `d`: A directory component at any depth is exactly `v2`.
- `e`: A directory component at any depth is exactly `models`.
- `f`: The filename ends with `.py`.

## Repository Evidence
Reuse a confirmed owner only when all six facts match the confirmed observation, even if filenames or directory layouts differ. A partial match can help infer a rule, but it does not confirm an owner. Incorrect feedback only rules out the submitted owner for that observation.

Confirmed signatures in this repository:
- H16 has all six facts false. Since every condition uses only positive facts, no condition can match, so `@example/core` is the default.
- When `a` is false and `b` and `d` are true, `@example/quality` is confirmed for exactly these observed `(c, e, f)` profiles: `(false, false, false)`, `(true, false, false)`, and `(true, true, true)`. Do not generalize from these observations to other profiles without checking the rules.
- For paths under `sdk/tests/payments/` with a `.py` filename and no `generated` or `models` directory, use `@example/payments`. H07 confirms the signature with a `v2` directory, and H12 separately confirms the signature without one.

For an unconfirmed signature, use all available feedback to infer the three ordered conditions and their owners. Each fact occurs exactly once across the conditions. Each condition is a single positive fact, two or three facts joined by AND or OR, `X AND (Y OR Z)`, or `X OR (Y AND Z)`. The three conditions and the default have distinct owners. Discard candidate rule sets that contradict confirmed labels or predict a label ruled out by incorrect feedback. In each remaining rule set, use the owner of the first true condition, or `@example/core` if none is true. If the remaining rule sets disagree on the owner, consult applicable repository evidence rather than treating the closest signature as a confirmation.

## References
Consult a linked note when applicable to the current path.
