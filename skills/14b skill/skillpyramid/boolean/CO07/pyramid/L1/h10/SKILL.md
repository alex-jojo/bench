---
name: CO-co07-h10
description: |
  Provisional Skill for Path Interpretation
---

# Provisional Skill for Path Interpretation

## Purpose
Determine the owning team for files in the `payments` module under `sdk/src/` or `sdk/tests/` paths, with fallback logic for unresolved cases.

## When to Use
When evaluating file ownership for paths that may involve `payments` directories or other patterns requiring team assignment.

## Inputs / Expected Context
- File path string to evaluate
- Contextual knowledge of directory structure and filename patterns

## Workflow
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`
2. [reuse skill: sdk-path-to-payments-team | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: unambiguous @example/payments team assignment]
3. If no match, evaluate other patterns like `generated`, `v2`, `models`, or `.py` extensions for alternative team assignments
4. Default to `@example/core` if no specific rules apply

## Verification
Confirm the path is correctly evaluated against the shared payment team rule first, then validate fallback logic for other patterns.

## Constraints / Guardrails
- Always prioritize the shared `payments` module detection rule
- Only apply fallback patterns when the shared rule does not match
- Avoid making assumptions about generated files or versioned directories without explicit rules

## Output
Team label based on path analysis, prioritizing `@example/payments` for payment module files
