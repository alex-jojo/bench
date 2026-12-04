---
name: CO-co03-h12
description: |
  **Skill:**
---

Delegates to shared path evaluation logic for quality team assignment when `models` directory is present and file is not a Python script.

# Quality Team Assignment via Path Evaluation

## Purpose
Trigger quality team ownership when a file path contains `models` (condition e) and the filename does not end with `.py` (negation of condition f), using the shared ordered-path-evaluation logic.

## When to Use
When evaluating file paths that include the `models` directory and are not Python files (`.py`), to determine if they should be assigned to the quality team via the shared evaluation sequence.

## Inputs / Expected Context
- A file path to evaluate
- The shared `ordered-path-evaluation` skill must be available for reuse

## Workflow
1. [reuse skill: ordered-path-evaluation | when: path contains `models` and file is not `.py` | provides: team ownership determination]
2. The shared logic will evaluate conditions a → b → c → d → e → f in sequence, and assign to `@example/quality` if the path contains `models` (condition e) and the filename does not end with `.py` (negation of condition f).

## Verification
- Confirm that the shared `ordered-path-evaluation` skill correctly identifies paths with `models` and non-`.py` files as `@example/quality`.
- Ensure that no other conditions (a, b, or other c/d/e/f) override this rule during evaluation.

## Constraints / Guardrails
- This skill only applies when the shared logic identifies a match for `models` and non-`.py` files.
- Rely on the ordered evaluation sequence to prevent conflicts with broader conditions (e.g., `sdk/tests/` paths).

## Output
- Team label `@example/quality` if conditions are met, otherwise fallback to default behavior via shared logic.
