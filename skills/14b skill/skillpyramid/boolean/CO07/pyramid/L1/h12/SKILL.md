---
name: CO-co07-h12
description: |
  **Skill Induction with Reuse:**
---

**Skill Induction:**  
Delegate payment module detection to `sdk-path-to-payments-team`. If the path starts with `sdk/tests/` and contains `v2`, label `@example/quality`. If the path contains `models` and ends with `.py`, label `@example/sdk-tooling`. Otherwise, default to `@example/core`.  

**Observations from H12:**  
- Path starts with `sdk/tests/` (fact **b** is true).  
- Contains `v1` (not `v2`, so fact **d** is false).  
- No `models` (fact **e** is false).  
- Filename ends with `.py` (fact **f** is true).  
- No `generated` (fact **c** is false).  

**Conclusion:**  
The `sdk-path-to-payments-team` skill unconditionally handles `sdk/src/payments/` and `sdk/tests/payments/` paths. Since this path does not match, we check for `v2`, `models`, or `.py` patterns. None of these conditions are met, so the default `@example/core` was applied.  

## Purpose
Determine the owning team for files in the `sdk` directory, leveraging a shared rule for `payments` module detection and applying specific conditions for other cases.

## When to Use
When evaluating file ownership for paths in the `sdk` directory, excluding `payments` module checks which are delegated.

## Inputs / Expected Context
- File path string to evaluate
- Contextual knowledge that `payments` module checks are handled by `sdk-path-to-payments-team`

## Workflow
1. [reuse skill: sdk-path-to-payments-team | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: unambiguous `@example/payments` assignment]
2. If the path starts with `sdk/tests/` and contains `v2`, assign `@example/quality`
3. If the path contains `models` and ends with `.py`, assign `@example/sdk-tooling`
4. Otherwise, default to `@example/core`

## Verification
Confirm that:
- `sdk-path-to-payments-team` is correctly invoked for `payments` module paths
- `v2`, `models`, and `.py` conditions are evaluated in sequence
- Default assignment applies when no other conditions are met

## Constraints / Guardrails
- This rule applies only to paths in the `sdk` directory
- `payments` module detection is strictly delegated to the shared skill
- `@example/quality` is only triggered for `v2` in `sdk/tests/` paths
- `@example/sdk-tooling` requires both `models` directory and `.py` extension

## Output
Team label based on path analysis, with `@example/payments` reserved for paths handled by the shared skill
