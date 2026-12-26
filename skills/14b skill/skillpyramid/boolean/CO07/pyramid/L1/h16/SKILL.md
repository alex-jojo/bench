---
name: CO-co07-h16
description: |
  **Skill:**
---

Reuse the `sdk-path-to-payments-team` skill to determine team ownership for paths starting with `sdk/tests/payments/`. This skill delegates to the shared logic that unconditionally maps `sdk/src/payments/` or `sdk/tests/payments/` paths to `@example/payments`, overriding other conditions like `v1`, `custom`, or `codecs` subdirectories.

**Unresolved Alternatives:**  
- No evidence yet rules out `@example/quality` for paths starting with `sdk/tests/` but not `payments`.  
- No evidence confirms or denies `@example/core` as a fallback for paths outside `sdk/src/` or `sdk/tests/`.  

# SDK Tests Payments Team Mapping

## Purpose
Determine the owning team for files in the `payments` module under `sdk/tests/` paths by reusing the shared logic for `sdk/src/payments/` and `sdk/tests/payments/` paths.

## When to Use
When evaluating file ownership for paths that start with `sdk/tests/payments/`.

## Inputs / Expected Context
- File path string to evaluate
- No other directory components or filename patterns need consideration

## Workflow
1. [reuse skill: sdk-path-to-payments-team | when: path starts with `sdk/tests/payments/` | provides: unambiguous `@example/payments` team assignment]
2. If the reuse reference confirms `@example/payments`, assign that team unconditionally
3. Ignore any other directory components (e.g., `v1`, `custom`, `codecs`) or filename patterns

## Verification
Confirm the path starts with `sdk/tests/payments/` and that the `sdk-path-to-payments-team` skill correctly returns `@example/payments` without evaluating other conditions.

## Constraints / Guardrails
- This rule applies only when `payments` is the immediate directory after `sdk/tests/`
- Relies entirely on the `sdk-path-to-payments-team` skill's verification of path structure
- Overrides all other potential team assignments for these paths

## Output
Team label `@example/payments` for qualifying paths
