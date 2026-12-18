---
name: sdk-team-ownership-rules
description: |
  Maps file paths to team ownership based on hierarchical directory conditions and filename patterns.
---

# SDK Team Ownership Rules

## Purpose
Determines the correct team for a file path by evaluating directory structure and filename patterns against a prioritized set of conditions.

## When to Use
When assigning ownership to files in the SDK repository, this rule set provides a deterministic way to map paths to teams based on predefined conditions.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v2/custom/codecs/refund_codec.py`)
- The evaluation order of conditions: a → b → (c/d/e) → f

## Workflow
1. **Check condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/` but not `sdk/tests/payments/`, assign to `@example/quality`.
3. **Check conditions c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`.
4. **Default to condition f**: If the filename ends with `.py` and no prior conditions match, assign to `@example/core`.

## Verification
- Confirm the path matches the expected condition (e.g., `sdk/tests/payments/...` for payments team).
- Validate that higher-priority conditions override lower-priority ones (e.g., `payments` directory overrides `v2`).

## Constraints / Guardrails
- Conditions are evaluated in strict order: a > b > (c/d/e) > f.
- Paths under `sdk/tests/payments/` always map to `@example/payments`, regardless of deeper directories.
- `.py` files default to `@example/core` only if no other conditions apply.

## Output
- Team ownership label: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`.
