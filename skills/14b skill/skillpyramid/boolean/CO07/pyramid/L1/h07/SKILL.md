---
name: CO-co07-h07
description: |
  Path-to-Team Mapping with Payments Override and Reuse
---

# Path-to-Team Mapping with Payments Override

## Purpose
Determine the owning team for files in the `v2` directory or Python files, with an override for the `payments` module using a shared atomic rule.

## When to Use
When evaluating file ownership for paths containing `v2` or `.py` files, but only after checking for the `payments` module via a shared rule.

## Inputs / Expected Context
- File path string to evaluate
- No other directory components or filename patterns need consideration beyond `v2`, `.py`, and `payments` module checks

## Workflow
1. [reuse skill: sdk-path-to-payments-team | when: payments path | provides: team assignment]
2. If the reuse skill returns `@example/payments`, assign unconditionally and skip further checks
3. If not, check if the path contains `v2` (fact **d**) **and** ends with `.py` (fact **f**)
4. If both conditions are met, assign `@example/quality`
5. Default to `@example/core` if none of the above conditions apply

## Verification
Confirm the reuse skill correctly identifies `@example/payments` for `sdk/src/payments/` or `sdk/tests/payments/` paths, and that `@example/quality` is only assigned when `v2` and `.py` are both present.

## Constraints / Guardrails
- The `sdk-path-to-payments-team` reuse skill must be evaluated first
- This skill only applies when the payments module check fails
- `@example/quality` is reserved for `v2` directories with Python files
- Default to `@example/core` for all other unclassified cases

## Output
Team label `@example/payments`, `@example/quality`, or `@example/core` based on path evaluation
