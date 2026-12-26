---
name: CO-co09-h20
description: |
  Determines the correct team for the file path `sdk/src/payments/v2/generated/models/refund.py` using path-based team assignment rules.
---

# CO-co09-h20: Path-Based Team Assignment

## Purpose
Assigns the correct team to a file path based on directory structure and filename rules using a prioritized condition evaluation.

## When to Use
- When determining team ownership for file paths in a codebase
- For implementing path-based team assignment logic
- When verifying file path structure against team assignment rules

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
1. [reuse skill: path-based-team-assignment | when: path starts with `sdk/src/payments/` | provides: team assignment based on path structure]
2. If no team is determined, default to `@example/core`

## Verification
- `sdk/src/payments/...` → `@example/payments`
- `sdk/src/generated/...` → `@example/quality`
- `sdk/src/v2/...` → `@example/core`
- `sdk/src/models/...` → `@example/sdk-tooling`
- `sdk/src/*.py` → `@example/core`

## Constraints / Guardrails
- Conditions are evaluated in strict priority order: `sdk/tests/` > `payments` directory > `generated` > `v2` > `models` > `.py`
- `generated` directories override all except `sdk/tests/`
- Default is only used when none of the conditions are met

## Output
Team assignment based on path structure and filename rules, following the prioritized condition evaluation order.
