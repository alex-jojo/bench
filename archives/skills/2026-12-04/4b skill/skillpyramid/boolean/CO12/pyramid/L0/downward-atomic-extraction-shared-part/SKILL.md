---
name: downward-atomic-extraction-shared-part
description: |
  Extracts the shared reusable operation for determining team ownership based on file path components.
---

# Downward Atomic Extraction - Shared Part

## Purpose
Identifies the shared reusable capability for determining team ownership based on file path components.

## When to Use
When evaluating file paths to determine team ownership, use this skill to extract the shared logic for checking directory components.

## Inputs / Expected Context
- File path to analyze
- Conditions to evaluate in order: a (payments), b (tests), c (generated), d (v2), e (models)

## Workflow
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If not, check for any directory component exactly `generated` (condition c).
4. If not, check for any directory component exactly `v2` (condition d).
5. If not, check for any directory component exactly `models` (condition e).
6. If none apply, use the default team `@example/core`.

## Verification
Confirm the team assignment by checking the first true condition in the ordered evaluation.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- The default team is used only when none of the conditions are met.
- The presence of `generated`, `v2`, or `models` in any directory component may influence the team assignment.

## Output
The team assigned based on the first true condition in the ordered evaluation.
