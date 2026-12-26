---
name: ordered-path-evaluation
description: |
  Evaluate file path conditions in sequence to determine team ownership
---

# Ordered Path Evaluation for Team Ownership

## Purpose
Systematically apply conditions a through f in sequence to determine the correct team ownership for a given file path based on predefined rules.

## When to Use
When determining the team ownership of a file path in the repository, following the structured evaluation order of conditions a to f.

## Inputs / Expected Context
- A file path to evaluate
- Knowledge of the conditions:
  - a: Directory immediately after `sdk/src/` or `sdk/tests/` is `payments`
  - b: Path starts with `sdk/tests/`
  - c: Any directory component is `generated`
  - d: Any directory component is `v2`
  - e: Any directory component is `models`
  - f: Filename ends with `.py`

## Workflow
1. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Check condition c/d/e/f**: If any directory component is `generated`, `v2`, or `models` (conditions c, d, e), or the filename ends with `.py` (condition f), assign to the corresponding team based on the first matching condition.
4. **Default**: If none of the above conditions are met, assign to `@example/core`.

## Verification
- Confirm that the evaluation order (a → b → c/d/e/f) is strictly followed.
- Ensure that the first true condition determines the team, and no subsequent conditions are evaluated once a match is found.

## Constraints / Guardrails
- Conditions are evaluated in the exact order specified (a, then b, then c/d/e/f).
- No condition overrides another unless explicitly stated in the task rules.
- Default to `@example/core` only when all conditions fail.

## Output
- A team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on the first true condition in the evaluation sequence.

[reuse skill: ordered-path-evaluation | when: evaluating path conditions | provides: team ownership determination]
