---
name: CO-co08-h15
description: |
  Determines team ownership for paths starting with `sdk/tests/` by delegating to directory structure analysis
---

# CO-co08-h15: Tests Path Team Assignment

## Purpose
Delegates directory structure analysis to determine team ownership for paths in the `sdk/tests/` namespace.

## When to Use
When evaluating file paths that start with `sdk/tests/` for team assignment.

## Inputs / Expected Context
- File path string
- Directory structure analysis rules (conditions a-f)

## Workflow
1. Check if the path starts with `sdk/tests/`:
   [reuse skill: directory-structure-analysis | when: path starts with `sdk/tests/` | provides: team assignment]
2. The analysis will prioritize condition b (`sdk/tests/`) over other conditions, ensuring correct team assignment.

## Verification
- Test `sdk/tests/orders/v2/custom/models/test_dispatch.py` → @example/quality
- Confirm that `sdk/tests/` prefix overrides other conditions like `v2` or `models`

## Constraints / Guardrails
- Only applies to paths starting with `sdk/tests/`
- Delegates full analysis to directory-structure-analysis skill
- Maintains condition precedence order (a > b > c > d > e > f)

## Output
Team assignment based on path structure:
- @example/quality (when path starts with `sdk/tests/`)
- @example/sdk-tooling (when other conditions apply)
- @example/core (when `v2` or `models` conditions apply)
